import numpy as np
import pandas as pd


def generate_student_performance(seed: int = 55, n: int = 1200) -> pd.DataFrame:
    """Generate synthetic student performance dataset (1,200 students, seed 55)."""
    rng = np.random.default_rng(seed)

    students = pd.DataFrame({
        "student_id": range(1, n + 1),
        "county": rng.choice(
            ["Nairobi", "Kisumu", "Nakuru", "Mombasa", "Nyeri", "Turkana"], n
        ),
        "school_type": rng.choice(["Public", "Private"], n, p=[0.75, 0.25]),
        "gender": rng.choice(["F", "M"], n),
        "attendance_rate": rng.beta(8, 2, n).round(2),
        "study_hours": rng.gamma(2.5, 2.0, n).round(1),
    })

    base = (
        35
        + 30 * students["attendance_rate"]
        + 2.2 * students["study_hours"]
        + np.where(students["school_type"] == "Private", 6, 0)
    )

    students["math"] = (base + rng.normal(0, 8, n)).clip(0, 100).round(0)
    students["english"] = (base + rng.normal(3, 7, n)).clip(0, 100).round(0)
    students["science"] = (base + rng.normal(-2, 9, n)).clip(0, 100).round(0)

    students.to_csv("student_performance.csv", index=False)
    return students


def generate_duka_sales(seed: int = 2026, n_orders: int = 1000) -> pd.DataFrame:
    """Generate synthetic Duka Electronics H1 2026 sales dataset (seed 2026)."""
    rng = np.random.default_rng(seed)

    order_ids = [f"ORD{i:05d}" for i in range(1, n_orders + 1)]
    dates = pd.to_datetime(
        rng.choice(pd.date_range("2026-01-01", "2026-06-30", freq="D"), size=n_orders)
    )
    branches = rng.choice(
        ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret"],
        size=n_orders,
        p=[0.34, 0.20, 0.16, 0.16, 0.14],
    )
    channels = rng.choice(
        ["In-store", "Online", "Phone"],
        size=n_orders,
        p=[0.55, 0.32, 0.13],
    )

    products = {
        "Smartphone X": (28500, "Mid-Range"),
        "4K Smart TV 55\"": (64000, "Premium"),
        "Laptop Pro 14": (89000, "Premium"),
        "Bluetooth Speaker": (6500, "Budget"),
        "Solar Power Bank": (4500, "Budget"),
        "Microwave Oven": (15500, "Mid-Range"),
    }
    product_names = list(products.keys())
    chosen_products = rng.choice(
        product_names, size=n_orders, p=[0.24, 0.16, 0.14, 0.18, 0.16, 0.12]
    )

    unit_prices = np.array([products[p][0] for p in chosen_products], dtype=float)
    price_bands = np.array([products[p][1] for p in chosen_products])
    quantities = rng.integers(1, 5, size=n_orders)

    df = pd.DataFrame({
        "order_id": order_ids,
        "order_date": dates.strftime("%Y-%m-%d"),
        "branch": branches,
        "channel": channels,
        "product": chosen_products,
        "price_band": price_bands,
        "quantity": quantities,
        "unit_price": unit_prices,
    })

    df.to_csv("duka_sales.csv", index=False)
    return df


if __name__ == "__main__":
    s_df = generate_student_performance(seed=55, n=1200)
    d_df = generate_duka_sales(seed=2026, n_orders=1000)
    print("student_performance.csv:", s_df.shape)
    print("duka_sales.csv:", d_df.shape)
