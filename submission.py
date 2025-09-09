{
  "metadata": {
    "kernelspec": {
      "name": "python",
      "display_name": "Python (Pyodide)",
      "language": "python"
    },
    "language_info": {
      "codemirror_mode": {
        "name": "python",
        "version": 3
      },
      "file_extension": ".py",
      "mimetype": "text/x-python",
      "name": "python",
      "nbconvert_exporter": "python",
      "pygments_lexer": "ipython3",
      "version": "3.8"
    }
  },
  "nbformat_minor": 5,
  "nbformat": 4,
  "cells": [
    {
      "id": "6c5c3913-56e0-4972-9483-368173d4347b",
      "cell_type": "code",
      "source": "import pandas as pd\nimport numpy as np\nimport math\n",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 1
    },
    {
      "id": "a61a6025-36d3-41d4-be95-8dcebae856d7",
      "cell_type": "code",
      "source": "def multiply_list(s: str) -> int:\n    if not s.strip():\n        return 0\n    numbers = list(map(int, s.split()))\n    result = 1\n    for num in numbers:\n        result *= num\n    return result",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 2
    },
    {
      "id": "10c94408-281b-458e-af36-0bb1aaa19d2d",
      "cell_type": "code",
      "source": "def count_common_chars(s: str) -> int:\n    word1, word2 = s.split()\n    return len(set(word1) & set(word2))",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 3
    },
    {
      "id": "159f2c1b-4421-4ec3-bbd4-6b557b6b13e3",
      "cell_type": "code",
      "source": "def sum_divisible_by_k(N: int, K: int) -> int:\n    if K == 0 or N < 1:\n        return -1\n    return sum(i for i in range(1, N + 1) if i % K == 0)",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 6
    },
    {
      "id": "b162d31f-560d-4ac0-8757-0c8fd6de38db",
      "cell_type": "code",
      "source": "def highest_common_factor(a: int, b: int) -> int:\n    return math.gcd(a, b)\n",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 5
    },
    {
      "id": "5d3bcc15-bcfa-4b50-8f83-6c75cb403253",
      "cell_type": "code",
      "source": "def get_minimum(data: list) -> int:\n    return min(data)\n",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 7
    },
    {
      "id": "682c296c-e848-4b8a-8b3e-d0a79bb49a1d",
      "cell_type": "code",
      "source": "def rename_col(df: pd.DataFrame, old: str, new: str) -> pd.DataFrame:\n    return df.rename(columns={old: new})",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": 8
    },
    {
      "id": "b21596c5-2cb1-4e67-8e14-365647a86ce2",
      "cell_type": "code",
      "source": "",
      "metadata": {
        "trusted": true
      },
      "outputs": [],
      "execution_count": null
    }
  ]
}