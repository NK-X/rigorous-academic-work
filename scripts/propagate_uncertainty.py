#!/usr/bin/env python3
"""Independently check first-order and Monte Carlo uncertainty propagation.

Input is a JSON file. Example:

{
  "expression": "360 * (1 - t / T)",
  "variables": {
    "t": {"value": 0.009, "standard_uncertainty": 0.0004, "distribution": "normal"},
    "T": {"value": 0.01084, "standard_uncertainty": 0.000054, "distribution": "normal"}
  },
  "correlations": [{"a": "t", "b": "T", "rho": 0.0}],
  "coverage_probability": 0.95,
  "samples": 200000,
  "seed": 20260809
}

All uncertainty inputs must already be standard uncertainties. The script is a
numerical cross-check, not a substitute for defining the measurand, distributions,
correlations, or coverage interpretation.
"""

from __future__ import annotations

import argparse
import ast
import json
import math
from pathlib import Path
from typing import Any

import numpy as np
ALLOWED_FUNCTIONS = {
    "sqrt": np.sqrt,
    "exp": np.exp,
    "log": np.log,
    "sin": np.sin,
    "cos": np.cos,
    "tan": np.tan,
    "asin": np.arcsin,
    "acos": np.arccos,
    "atan": np.arctan,
    "abs": np.abs,
}
ALLOWED_CONSTANTS = {"pi": math.pi, "e": math.e}


def parse_expression(expression: str, variable_names: set[str]) -> ast.Expression:
    """Parse and validate a restricted arithmetic expression."""

    tree = ast.parse(expression, mode="eval")
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            if node.id not in variable_names | set(ALLOWED_FUNCTIONS) | set(ALLOWED_CONSTANTS):
                raise ValueError(f"Unknown name in expression: {node.id}")
        elif isinstance(node, ast.Call):
            if (
                not isinstance(node.func, ast.Name)
                or node.func.id not in ALLOWED_FUNCTIONS
                or node.keywords
            ):
                raise ValueError("Only approved mathematical function calls are allowed")
        elif not isinstance(
            node,
            (
                ast.Expression,
                ast.Constant,
                ast.Load,
                ast.UnaryOp,
                ast.UAdd,
                ast.USub,
                ast.BinOp,
                ast.Add,
                ast.Sub,
                ast.Mult,
                ast.Div,
                ast.Pow,
                ast.Name,
                ast.Call,
            ),
        ):
            raise ValueError(f"Unsupported expression element: {ast.dump(node)}")
    return tree


def evaluate_expression(node: ast.AST, values: dict[str, Any]) -> Any:
    """Evaluate an already validated expression for scalars or NumPy arrays."""

    if isinstance(node, ast.Expression):
        return evaluate_expression(node.body, values)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return float(node.value)
    if isinstance(node, ast.Name):
        if node.id in values:
            return values[node.id]
        return ALLOWED_CONSTANTS[node.id]
    if isinstance(node, ast.UnaryOp):
        operand = evaluate_expression(node.operand, values)
        return operand if isinstance(node.op, ast.UAdd) else -operand
    if isinstance(node, ast.BinOp):
        left = evaluate_expression(node.left, values)
        right = evaluate_expression(node.right, values)
        if isinstance(node.op, ast.Add):
            return left + right
        if isinstance(node.op, ast.Sub):
            return left - right
        if isinstance(node.op, ast.Mult):
            return left * right
        if isinstance(node.op, ast.Div):
            return left / right
        if isinstance(node.op, ast.Pow):
            return left**right
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        return ALLOWED_FUNCTIONS[node.func.id](
            *[evaluate_expression(argument, values) for argument in node.args]
        )
    raise ValueError(f"Unsupported expression element: {ast.dump(node)}")


def load_spec(path: Path) -> dict[str, Any]:
    spec = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(spec.get("variables"), dict) or not spec["variables"]:
        raise ValueError("The JSON input requires a non-empty 'variables' object")
    if not isinstance(spec.get("expression"), str):
        raise ValueError("The JSON input requires an 'expression' string")
    return spec


def build_covariance(
    names: list[str], std_uncertainties: np.ndarray, correlations: list[dict[str, Any]]
) -> np.ndarray:
    correlation = np.eye(len(names), dtype=float)
    positions = {name: index for index, name in enumerate(names)}
    for item in correlations:
        a, b, rho = item["a"], item["b"], float(item["rho"])
        if a not in positions or b not in positions:
            raise ValueError(f"Unknown variable in correlation: {a}, {b}")
        if not -1.0 <= rho <= 1.0:
            raise ValueError(f"Correlation must be between -1 and 1: {rho}")
        i, j = positions[a], positions[b]
        correlation[i, j] = correlation[j, i] = rho
    eigenvalues = np.linalg.eigvalsh(correlation)
    if eigenvalues.min() < -1e-10:
        raise ValueError("The correlation matrix is not positive semidefinite")
    return correlation * np.outer(std_uncertainties, std_uncertainties)


def draw_samples(
    rng: np.random.Generator,
    names: list[str],
    means: np.ndarray,
    std_uncertainties: np.ndarray,
    distributions: list[str],
    covariance: np.ndarray,
    samples: int,
) -> np.ndarray:
    has_correlation = np.any(np.abs(covariance - np.diag(np.diag(covariance))) > 1e-15)
    if has_correlation:
        if any(distribution != "normal" for distribution in distributions):
            raise ValueError("Non-zero correlation is supported only for normal inputs")
        return rng.multivariate_normal(means, covariance, size=samples)

    draws = np.empty((samples, len(names)), dtype=float)
    for index, distribution in enumerate(distributions):
        mean, uncertainty = means[index], std_uncertainties[index]
        if distribution == "normal":
            draws[:, index] = rng.normal(mean, uncertainty, size=samples)
        elif distribution == "uniform":
            half_width = uncertainty * math.sqrt(3.0)
            draws[:, index] = rng.uniform(mean - half_width, mean + half_width, size=samples)
        elif distribution == "triangular":
            half_width = uncertainty * math.sqrt(6.0)
            draws[:, index] = rng.triangular(
                mean - half_width, mean, mean + half_width, size=samples
            )
        else:
            raise ValueError(f"Unsupported distribution for {names[index]}: {distribution}")
    return draws


def analyse(spec: dict[str, Any], samples_override: int | None, seed_override: int | None) -> dict[str, Any]:
    names = list(spec["variables"])
    expression = parse_expression(spec["expression"], set(names))

    means = np.array([float(spec["variables"][name]["value"]) for name in names])
    std_uncertainties = np.array(
        [float(spec["variables"][name]["standard_uncertainty"]) for name in names]
    )
    if np.any(std_uncertainties < 0):
        raise ValueError("Standard uncertainties must be non-negative")
    distributions = [
        str(spec["variables"][name].get("distribution", "normal")).lower() for name in names
    ]
    covariance = build_covariance(names, std_uncertainties, spec.get("correlations", []))

    centre = {name: means[index] for index, name in enumerate(names)}
    estimate = float(evaluate_expression(expression, centre))
    sensitivities = []
    for index, name in enumerate(names):
        scale = max(abs(means[index]), std_uncertainties[index], 1e-8)
        step = 1e-5 * scale
        lower_values = dict(centre)
        upper_values = dict(centre)
        lower_values[name] -= step
        upper_values[name] += step
        derivative = (
            float(evaluate_expression(expression, upper_values))
            - float(evaluate_expression(expression, lower_values))
        ) / (2.0 * step)
        sensitivities.append(derivative)
    sensitivities = np.asarray(sensitivities, dtype=float)
    linear_variance = float(sensitivities @ covariance @ sensitivities.T)
    if linear_variance < -1e-12:
        raise ValueError("Computed negative variance; inspect the covariance model")
    linear_standard_uncertainty = math.sqrt(max(0.0, linear_variance))

    sample_count = int(samples_override or spec.get("samples", 100_000))
    if sample_count < 1_000:
        raise ValueError("Use at least 1,000 Monte Carlo samples")
    seed = int(seed_override if seed_override is not None else spec.get("seed", 20260809))
    rng = np.random.default_rng(seed)
    inputs = draw_samples(
        rng, names, means, std_uncertainties, distributions, covariance, sample_count
    )
    sample_values = {name: inputs[:, index] for index, name in enumerate(names)}
    output = np.asarray(evaluate_expression(expression, sample_values), dtype=float)
    output = np.broadcast_to(output, (sample_count,)).astype(float, copy=False)
    finite = output[np.isfinite(output)]
    if len(finite) != sample_count:
        raise ValueError(f"Non-finite Monte Carlo outputs: {sample_count - len(finite)}")

    coverage = float(spec.get("coverage_probability", 0.95))
    if not 0.0 < coverage < 1.0:
        raise ValueError("coverage_probability must lie between 0 and 1")
    alpha = (1.0 - coverage) / 2.0
    lower, median, upper = np.quantile(finite, [alpha, 0.5, 1.0 - alpha])

    diagonal_contributions = (sensitivities * std_uncertainties) ** 2
    return {
        "expression": spec["expression"],
        "estimate_at_input_means": estimate,
        "variables": {
            name: {
                "value": means[index],
                "standard_uncertainty": std_uncertainties[index],
                "distribution": distributions[index],
                "sensitivity_coefficient": sensitivities[index],
                "diagonal_variance_contribution": diagonal_contributions[index],
            }
            for index, name in enumerate(names)
        },
        "covariance_matrix": covariance.tolist(),
        "first_order": {
            "combined_standard_uncertainty": linear_standard_uncertainty,
            "variance": linear_variance,
        },
        "monte_carlo": {
            "samples": sample_count,
            "seed": seed,
            "mean": float(np.mean(finite)),
            "standard_deviation": float(np.std(finite, ddof=1)),
            "median": float(median),
            "coverage_probability": coverage,
            "central_coverage_interval": [float(lower), float(upper)],
        },
        "relative_difference_mc_vs_first_order_percent": (
            100.0 * (float(np.std(finite, ddof=1)) - linear_standard_uncertainty)
            / linear_standard_uncertainty
            if linear_standard_uncertainty > 0
            else None
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON measurement-model specification")
    parser.add_argument("--samples", type=int, help="Override Monte Carlo sample count")
    parser.add_argument("--seed", type=int, help="Override random seed")
    parser.add_argument("--output", type=Path, help="Optional JSON output path")
    args = parser.parse_args()

    result = analyse(load_spec(args.input), args.samples, args.seed)
    rendered = json.dumps(result, indent=2, ensure_ascii=False)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
