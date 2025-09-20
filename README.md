# Uncovering Hidden Customer Segmentation via Product Affinity Analysis in E-commerce Sales

**Overview:**

This project performs Exploratory Data Analysis (EDA) on e-commerce sales data to uncover hidden customer segments based on product co-purchase patterns.  The analysis aims to identify lucrative customer groups for targeted marketing campaigns, ultimately improving sales conversion rates.  The project utilizes association rule mining techniques to discover frequently bought-together products and subsequently segments customers based on these affinities.

**Technologies Used:**

* Python 3
* Pandas
* NumPy
* Matplotlib
* Seaborn
* (Add other libraries if used, e.g., scikit-learn for more advanced modeling)


**How to Run:**

1. **Clone the repository:**  `git clone <repository_url>`
2. **Install dependencies:** `pip install -r requirements.txt`
3. **Run the analysis:** `python main.py`


**Example Output:**

The script will print key findings to the console, including:

* Summary statistics of the sales data.
* Frequent product co-purchase patterns (e.g., "Customers who bought Product A also frequently bought Product B").
*  A description of identified customer segments based on product affinities.

Additionally, the project will generate several visualization files (e.g., `.png` files) in the `output` directory, including:

* Charts visualizing sales trends over time.
* Visualizations illustrating product co-purchase relationships (e.g., heatmaps).
* Plots showing the characteristics of identified customer segments.


**Data:**

*(Optional: Add a section describing the data used, its source, and any preprocessing steps performed.)*  For example:  "The dataset used in this analysis is a synthetically generated dataset mimicking real e-commerce sales data.  It includes information on customer IDs, product IDs, purchase dates, and quantities.  Data preprocessing steps included handling missing values and data cleaning."


**Further Development:**

*(Optional: Add a section outlining potential future improvements or extensions to the project.)* For example:  "Future work could involve incorporating more sophisticated clustering algorithms to refine customer segmentation or integrating the findings into a recommendation system."