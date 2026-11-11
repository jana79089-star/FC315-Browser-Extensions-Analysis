import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load the browser extensions dataset
df = pd.read_excel("extensions_data.xlsx")

# Display basic dataset information
print("=== Browser Extensions Permission Analysis ===")
print("Total Extensions:", len(df))

print("\n=== First 5 Extensions ===")
print(df.head())

print("\n=== Dataset Columns ===")
print(df.columns.tolist())

print("\n=== Missing Values ===")
print(df.isnull().sum())


# Analyze extension categories
print("\n=== Extensions by Category ===")

category_counts = df["category"].value_counts()

print(category_counts)

print("\nTotal Categories:", df["category"].nunique())


# Analyze broad access permissions
print("\n=== Broad Access Analysis ===")

broad_access_counts = df["broad_access"].astype(str).str.strip().str.lower().value_counts()

print(broad_access_counts)

print("\n=== Broad Access Percentages ===")
broad_access_percentages = (
    df["broad_access"]
    .astype(str)
    .str.strip()
    .str.lower()
    .value_counts(normalize=True) * 100
)

print(broad_access_percentages.round(2))


# Analyze permission justification
print("\n=== Permission Justification Analysis ===")

justification_counts = (
    df["justified"]
    .astype(str)
    .str.strip()
    .str.lower()
    .value_counts()
)

print(justification_counts)

print("\n=== Permission Justification Percentages ===")

justification_percentages = (
    df["justified"]
    .astype(str)
    .str.strip()
    .str.lower()
    .value_counts(normalize=True) * 100
)

print(justification_percentages.round(2))


# Compare broad access across extension categories
print("\n=== Broad Access by Category ===")

category_analysis = df.copy()

category_analysis["broad_access"] = (
    category_analysis["broad_access"]
    .astype(str)
    .str.strip()
    .str.lower()
)

category_summary = category_analysis.groupby("category").agg(
    total_extensions=("name", "count"),
    broad_access_count=("broad_access", lambda x: (x == "yes").sum())
)

category_summary["broad_access_percentage"] = (
    category_summary["broad_access_count"]
    / category_summary["total_extensions"] * 100
).round(2)

category_summary = category_summary.sort_values(
    by="broad_access_percentage",
    ascending=False
)

print(category_summary.to_string())


# Create a folder to save charts
charts_folder = Path("charts")
charts_folder.mkdir(exist_ok=True)

# Create a bar chart for broad access by category
plt.figure(figsize=(12, 7))

plt.barh(
    category_summary.index,
    category_summary["broad_access_percentage"],
    color="steelblue"
)

plt.xlabel("Broad Access Percentage (%)")
plt.ylabel("Extension Category")
plt.title("Broad Access Permissions by Extension Category")

plt.xlim(0, 110)
plt.gca().invert_yaxis()

# Display percentage labels on bars
for i, value in enumerate(category_summary["broad_access_percentage"]):
    plt.text(value + 1, i, f"{value:.1f}%", va="center")

plt.tight_layout()

# Save the chart
plt.savefig(
    charts_folder / "broad_access_by_category.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nChart saved successfully!")


# Create a pie chart for permission justification
plt.figure(figsize=(8, 8))

plt.pie(
    justification_counts.values,
    labels=justification_counts.index.str.title(),
    autopct="%1.1f%%",
    startangle=90,
    colors=["#66BB6A", "#FFCA28", "#EF5350"]
)

plt.title("Permission Justification Distribution")

plt.tight_layout()

plt.savefig(
    charts_folder / "permission_justification.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Permission justification chart saved successfully!")


# Analyze average permission count by category
print("\n=== Average Permissions by Category ===")

permission_data = df.copy()

permission_data["permission_count"] = pd.to_numeric(
    permission_data["permission_count"],
    errors="coerce"
)

average_permissions = (
    permission_data.groupby("category")["permission_count"]
    .mean()
    .sort_values(ascending=False)
)

print(average_permissions.round(2).to_string())

print("\n=== Overall Average Permissions ===")
print(round(permission_data["permission_count"].mean(), 2))


# Create average permissions chart
plt.figure(figsize=(12, 7))

plt.barh(
    average_permissions.index,
    average_permissions.values,
    color="teal"
)

plt.xlabel("Average Number of Permissions")
plt.ylabel("Extension Category")
plt.title("Average Permissions by Extension Category")

plt.xlim(0, average_permissions.max() + 0.7)
plt.gca().invert_yaxis()

# Display average values on bars
for i, value in enumerate(average_permissions.values):
    plt.text(value + 0.05, i, f"{value:.2f}", va="center")

plt.tight_layout()

plt.savefig(
    charts_folder / "average_permissions_by_category.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Average permissions chart saved successfully!")


# Analyze different permission types
print("\n=== Permission Types Analysis ===")

permission_types = [
    "history_access",
    "manage_extensions",
    "privacy_settings",
    "notifications",
    "native_messaging",
    "downloads",
    "location",
    "screen_capture",
    "clipboard"
]

permission_counts = {}

for permission in permission_types:
    values = (
        df[permission]
        .astype(str)
        .str.strip()
        .str.lower()
    )

    permission_counts[permission] = (values == "yes").sum()

permission_summary = pd.Series(
    permission_counts
).sort_values(ascending=False)

print(permission_summary.to_string())


# Create a chart for permission types
plt.figure(figsize=(11, 6))

permission_labels = [
    name.replace("_", " ").title()
    for name in permission_summary.index
]

plt.barh(
    permission_labels,
    permission_summary.values,
    color="mediumpurple"
)

plt.xlabel("Number of Extensions")
plt.ylabel("Permission Type")
plt.title("Distribution of Permission Types")

plt.xlim(0, permission_summary.max() + 3)
plt.gca().invert_yaxis()

# Display count labels
for i, value in enumerate(permission_summary.values):
    plt.text(value + 0.2, i, str(value), va="center")

plt.tight_layout()

plt.savefig(
    charts_folder / "permission_types_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Permission types chart saved successfully!")


# Analyze Firefox availability
print("\n=== Firefox Availability Analysis ===")

firefox_values = (
    df["firefox_available"]
    .astype(str)
    .str.strip()
    .str.lower()
)

firefox_counts = firefox_values.value_counts()

print(firefox_counts.to_string())

print("\n=== Firefox Availability Percentages ===")

firefox_percentages = (
    firefox_values.value_counts(normalize=True) * 100
)

print(firefox_percentages.round(2).to_string())

# Validate availability values
unexpected_values = set(firefox_values) - {"yes", "no"}

if unexpected_values:
    print("\nValues requiring review:", unexpected_values)


# Create Firefox availability chart
firefox_chart_counts = firefox_counts.reindex(
    ["yes", "no"], fill_value=0
)

plt.figure(figsize=(8, 8))

plt.pie(
    firefox_chart_counts.values,
    labels=["Available on Firefox", "Not Available on Firefox"],
    autopct="%1.1f%%",
    startangle=90,
    colors=["#4CAF50", "#FF9800"]
)

plt.title("Firefox Availability of Browser Extensions")

plt.tight_layout()

plt.savefig(
    charts_folder / "firefox_availability.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Firefox availability chart saved successfully!")


# Create an output folder for CSV files
output_folder = Path("output")
output_folder.mkdir(exist_ok=True)

# Export the complete dataset
df.to_csv(
    output_folder / "extensions_data.csv",
    index=False,
    encoding="utf-8-sig"
)

# Export broad access analysis by category
category_summary.to_csv(
    output_folder / "broad_access_by_category.csv",
    encoding="utf-8-sig"
)

# Export average permissions by category
average_permissions.rename(
    "average_permissions"
).to_csv(
    output_folder / "average_permissions_by_category.csv",
    encoding="utf-8-sig"
)

# Export permission type counts
permission_summary.rename(
    "extension_count"
).to_csv(
    output_folder / "permission_types_summary.csv",
    encoding="utf-8-sig"
)

# Export Firefox availability
firefox_summary = pd.DataFrame({
    "count": firefox_counts,
    "percentage": firefox_percentages.round(2)
})

firefox_summary.to_csv(
    output_folder / "firefox_availability_summary.csv",
    encoding="utf-8-sig"
)

# Export permission justification
justification_summary = pd.DataFrame({
    "count": justification_counts,
    "percentage": justification_percentages.round(2)
})

justification_summary.to_csv(
    output_folder / "permission_justification_summary.csv",
    encoding="utf-8-sig"
)

print("\nAll CSV files exported successfully!")


# Validate dataset quality
print("\n=== Data Validation ===")

# Check duplicate extension names
duplicate_names = df["name"].duplicated().sum()
print("Duplicate Extension Names:", duplicate_names)

# Check missing extension names
missing_names = df["name"].isna().sum()
print("Missing Extension Names:", missing_names)

# Validate broad access values
valid_broad_access = {"yes", "no"}

invalid_broad_access = set(
    df["broad_access"].astype(str).str.strip().str.lower()
) - valid_broad_access

print("Invalid Broad Access Values:", invalid_broad_access)

# Validate permission justification values
valid_justification = {
    "justified",
    "questionable",
    "unjustified"
}

invalid_justification = set(
    df["justified"].astype(str).str.strip().str.lower()
) - valid_justification

print("Invalid Justification Values:", invalid_justification)

# Check records requiring manual review
review_records = df[
    df["needs_review"].astype(str).str.strip().str.lower() == "yes"
]

print("Extensions Requiring Review:", len(review_records))

print("\n=== Extensions Requiring Review ===")
print(review_records[["name", "category", "notes"]].to_string(index=False))


# Analyze recorded ownership changes
print("\n=== Ownership Change Analysis ===")

ownership_values = (
    df["ownership_change"]
    .fillna("unknown")
    .astype(str)
    .str.strip()
    .str.lower()
)

ownership_counts = ownership_values.value_counts()

print(ownership_counts.to_string())

print("\n=== Ownership Change Percentages ===")

ownership_percentages = (
    ownership_values.value_counts(normalize=True) * 100
).round(2)

print(ownership_percentages.to_string())


# Create ownership change visualization
ownership_chart = ownership_counts.reindex(
    ["no", "unknown"],
    fill_value=0
)

plt.figure(figsize=(8, 8))

plt.pie(
    ownership_chart.values,
    labels=["No Recorded Change", "Unknown"],
    autopct="%1.1f%%",
    startangle=90,
    colors=["#42A5F5", "#BDBDBD"]
)

plt.title("Recorded Ownership Change Status")

plt.tight_layout()

plt.savefig(
    charts_folder / "ownership_change.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# Export ownership change statistics
ownership_summary = pd.DataFrame({
    "count": ownership_counts,
    "percentage": ownership_percentages
})

ownership_summary.to_csv(
    output_folder / "ownership_change_summary.csv",
    encoding="utf-8-sig"
)

print("Ownership change chart and CSV saved successfully!")
