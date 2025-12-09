import matplotlib.pyplot as plt

def show_category_distribution_bar(df, col_container):
    """
    Draws a bar chart showing how many test cases belong
    to Positive / Negative / Edge categories.
    """

    if "Category" not in df.columns:
        col_container.warning("No 'Category' field found in parsed test cases.")
        return

    # Count per category
    category_counts = df["Category"].value_counts().reset_index()
    category_counts.columns = ["Category", "Count"]

    # Draw chart inside the specific column sent as argument
    col_container.subheader("📊 Test Case Category Distribution")
    col_container.bar_chart(category_counts.set_index("Category"))

def show_category_distribution_pie(df, col_container):
    """
    Draws a pie chart showing distribution of Positive/Negative/Edge test cases.
    """
    if "Category" not in df.columns:
        col_container.warning("No 'Category' field found in parsed test cases.")
        return

    counts = df["Category"].value_counts()

    col_container.subheader("📊 Test Case Category Distribution")
    # ---- Pie chart ----
    fig, ax = plt.subplots()

    ax.pie(
        counts.values,
        labels=counts.index,
        autopct='%1.1f%%',
        startangle=90
    )
    ax.axis('equal')  # Makes pie circular

    col_container.pyplot(fig)