
# Blinkit Delivery SLA Diagnostic

## Project Overview

**Project:** Blinkit Delivery SLA Diagnostic — Where the 10-Minute Promise Breaks, Why, and the Three Fixes to Make First

**Program:** Business Analytics with Gen & Agentic AI  
**Institution:** BITSoM  
**Domain:** Quick Commerce  
**Dataset:** Synthetic order-level delivery dataset  
**Analysis period:** 5 October – 1 November 2026

## Business Problem

The project investigates where a 10-minute delivery promise is underperforming across selected Mumbai and Bengaluru clusters.

The analysis identifies delivery bottlenecks, examines relationships between operational variables and delivery time, and recommends three operational improvement opportunities.

The dataset is synthetic and does not represent verified internal Blinkit operational records.

## Project Objectives

1. Assess data quality and clean the raw dataset reproducibly.
2. Identify delivery SLA bottlenecks by cluster, time band and category.
3. Use statistical tests to distinguish observed differences from uncertain signals.
4. Build regression models to examine factors associated with delivery time.
5. Estimate simplified operational improvement scenarios.
6. Design an operations co-pilot agent and verify its outputs against project evidence.

## Repository Structure

```text
.
├── README.md
├── requirements.txt
├── generate_data.py
├── helpers.py
├── code/
│   ├── part_a.py
│   ├── part_b.py
│   └── part_c.py
├── outputs/
│   ├── fingerprint.txt
│   ├── part_a_results.txt
│   ├── part_b_results.txt
│   ├── part_c_results.txt
│   ├── part_b_cell_table.csv
│   ├── part_b_band_table.csv
│   ├── part_b_category_table.csv
│   ├── part_b_cluster_table.csv
│   ├── part_c_regression.csv
│   └── part_c_residual_by_cluster.csv
├── docs/
│   ├── kpi_tree.md
│   ├── data_dictionary.md
│   ├── part_b_findings.md
│   ├── part_c_findings.md
│   ├── chart_spec.md
│   └── executive_memo.md
└── agent/
    ├── agent_spec.md
    ├── grounding_pack.md
    ├── baseline_run.md
    ├── run_1.md
    └── verification_log.md
