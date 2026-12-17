\# OrderFlow – Order \& Inventory Management System



A web-based order and inventory management application developed using \*\*Python, Django, SQLite, HTML and CSS\*\*.



OrderFlow helps manage products, process customer orders, monitor stock availability and maintain inventory movement records through a simple web interface.



\## ✨ Features



\- \*\*Product Management:\*\* Maintain product details, SKU, category, price and stock quantity.

\- \*\*Order Processing:\*\* Capture customer details and place orders.

\- \*\*Stock Validation:\*\* Check product availability before confirming an order.

\- \*\*Automatic Stock Updates:\*\* Reduce inventory when an order is placed.

\- \*\*Inventory Tracking:\*\* Record stock movements for order-related changes.

\- \*\*Order Management:\*\* Store order details, items, quantities and order status.

\- \*\*Django Admin:\*\* Manage application data through Django's administration panel.



\## 🛠️ Technology Stack



| Technology | Purpose |

|---|---|

| Python | Backend programming |

| Django | Web framework |

| SQLite | Database |

| HTML | Page structure |

| CSS | Styling |

| Git \& GitHub | Version control |



\## 🏗️ Project Structure



```text

OrderFlow/

│

├── orderflow/

│   ├── settings.py

│   ├── urls.py

│   └── ...

│

├── store/

│   ├── models.py

│   ├── views.py

│   ├── admin.py

│   ├── urls.py

│   └── ...

│

├── manage.py

├── .gitignore

└── README.md

```



\## ⚙️ Installation and Setup



\### 1. Clone the repository



```bash

git clone https://github.com/shagin-spec/orderflow.git

cd orderflow

```



\### 2. Create a virtual environment



```bash

python -m venv venv

```



\### 3. Activate the environment



\*\*Windows:\*\*



```bash

venv\\Scripts\\activate

```



\### 4. Install Django



```bash

pip install django

```



\### 5. Apply database migrations



```bash

python manage.py migrate

```



\### 6. Start the development server



```bash

python manage.py runserver

```



Open your browser:



```text

http://127.0.0.1:8000/

```



\## 🔄 Order Processing Workflow



1\. Customer views the available products.

2\. Customer enters the required details and order quantity.

3\. Application validates the available stock.

4\. An order and its corresponding order item are created.

5\. Product stock is automatically reduced.

6\. A stock movement record is created.



Database operations are handled using Django ORM, with transaction management to maintain data consistency during order processing.



\## 🎯 What I Learned



\- Building web applications using Django.

\- Designing relational database models.

\- Implementing CRUD operations.

\- Handling form submissions and server-side validation.

\- Managing inventory updates and database transactions.

\- Using Git and GitHub for source-code management.



\## 🚀 Future Improvements



\- Complete return and refund processing.

\- Advanced sales and inventory reports.

\- User authentication and role-based access.

\- Improved dashboard and analytics.



\## 👩‍💻 Developer



\*\*A. Shagin Banu\*\*



B.Sc. Information Technology



\[GitHub](https://github.com/shagin-spec)



\---



\*OrderFlow is an academic project developed to explore backend web development, database management and real-world order processing workflows.\*

