# Multi-Agent AI Research System

A production-style multi-agent research assistant built with **Streamlit**, **LangChain**, **OpenRouter**, **Tavily Search**, and **BeautifulSoup**.

This project automates the research workflow by:
- searching for relevant and recent information,
- extracting deeper content from the most useful source,
- generating a structured report,
- and reviewing the output with a critic agent.

The result is a compact but practical research pipeline that demonstrates how multiple AI agents can collaborate to produce higher-quality research output.

---

## Table of Contents

- [Overview](#overview)
- [Key Capabilities](#key-capabilities)
- [System Architecture](#system-architecture)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Getting Started](#getting-started)
- [Environment Variables](#environment-variables)
- [Running the Application](#running-the-application)
- [Deployment](#deployment)
- [Development Notes](#development-notes)
- [Future Improvements](#future-improvements)
- [Security Best Practices](#security-best-practices)
- [Author](#author)
- [License](#license)

---

## Overview

This project is designed as a multi-agent research system for generating structured, topic-based reports from web sources.

Instead of relying on a single prompt to an LLM, the application breaks the process into focused stages:

1. **Search Agent** — discovers current and relevant sources on the web.
2. **Reader Agent** — selects a source and extracts deeper content from the page.
3. **Writer Chain** — synthesizes the gathered information into a readable report.
4. **Critic Chain** — evaluates the report and returns a score, strengths, and improvement notes.

The application is presented through a modern **Streamlit** interface with progress indicators, tabs, metrics, and downloadable output.

---

## Key Capabilities

- Web search for recent and relevant information
- URL scraping for deeper reading
- Multi-step research workflow
- Structured report generation
- Automated critique and quality scoring
- Interactive Streamlit dashboard
- Downloadable Markdown report
- Clean and responsive user interface

---

## System Architecture

The system follows a simple but effective research pipeline:

```text
User Input
   ↓
Search Agent
   ↓
Reader Agent
   ↓
Writer Chain
   ↓
Critic Chain
   ↓
Final Report + Feedback
