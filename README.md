## 📘 Project Overview

This repository contains the full implementation for the written assignment of the course:

**DLMDSPWP01 – Programming with Python  
Master of Science – Computer Science  
IU International University of Applied Sciences**

The project implements a complete, modular Python data-processing pipeline that:

- Selects ideal functions using **Least-Squares regression**
- Maps test data using the **√2 deviation rule**
- Stores results in a **SQLite database** using SQLAlchemy ORM
- Generates interactive **Bokeh visualizations**
- Follows object-oriented design with encapsulation & inheritance
- Includes **unit tests** for the core logic

The datasets (**train.csv**, **ideal.csv**, **test.csv**) were provided by the IU course tutor.

This repository corresponds to the code included in **Appendix B** of the written assignment.

---

## 📁 Project Structure

```

project-root/
│
├── data/
│   ├── train.csv
│   ├── ideal.csv
│   └── test.csv
│
├── main.py
├── database.py
├── data_loader.py
├── selector.py
├── mapper.py
├── visualizer.py
├── models.py
├── exceptions.py
│
├── tests/
│   └── test_assignment.py
│
├── requirements.txt
└── README.md

````

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/ahmedragabshaban/integrating-least-squares-and-data-mapping.git
cd integrating-least-squares-and-data-mapping
````

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Running the Program

Run the full pipeline:

```bash
python3 main.py
```

This will:

1. Load `train.csv`, `ideal.csv`, and `test.csv`
2. Store them inside **assignment.db** (SQLite)
3. Select the 4 best ideal functions via Least-Squares SSE
4. Map test points using:
   `|y_test - y_ideal(x)| <= max_training_deviation * sqrt(2)`
5. Generate **plots.html** with Bokeh visualizations

### Output Files:

* `assignment.db`
* `plots.html`

---

## 🧪 Running Unit Tests

Unit tests check:

* Least-Squares function selection
* Test point mapping logic
* SQLite integration
* End-to-end behavior

Run tests:

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

Example output:

```
----------------------------------------------------------------------
Ran 3 tests in 0.012s

OK
```

---

## 🧠 Key Concepts Demonstrated

### ✔ Least-Squares Regression (SSE Minimisation)

Used to determine which of the 50 ideal functions best fits each training function.

### ✔ √2 Deviation Mapping

A test point is mapped only when:

```
|y_test - y_ideal(x)| <= max_training_deviation * sqrt(2)
```

### ✔ Object-Oriented Architecture

* `DatabaseManager` → Base DB class
* `SQLiteManager` → Inherits and implements SQLite use
* Modules: `DataLoader`, `IdealFunctionSelector`, `TestDataMapper`, `Visualizer`

### ✔ SQLAlchemy ORM

Manages:

* `training_data`
* `ideal_functions`
* `test_mapping`

### ✔ Custom Exceptions

Improves clarity and error handling:

* `DataValidationError`
* `DatabaseError`

### ✔ Bokeh Visualizations

Interactive HTML showing:

* Training data vs. ideal curves
* Mapped test points vs. ideal functions

---

## 📦 Dependencies

Listed in `requirements.txt`:

```
sqlalchemy==2.0.23
pandas==2.1.1
bokeh==3.2.2
numpy==1.26.0
jinja2==3.1.2
typing-extensions==4.8.0
```

Install with:

```bash
pip install -r requirements.txt
```

---

## 📚 References

* Python documentation — [https://docs.python.org/3/](https://docs.python.org/3/)
* Pandas — [https://pandas.pydata.org/](https://pandas.pydata.org/)
* SQLAlchemy — [https://www.sqlalchemy.org/](https://www.sqlalchemy.org/)
* Bokeh — [https://docs.bokeh.org/](https://docs.bokeh.org/)
* IU Course Material — DLMDSPWP01 (Programming with Python)

---

## 📝 Notes

This repository contains **exactly** the same source code submitted in:

### **Appendix B — Python Source Code**

Of the official written assignment PDF.

Additional items (screenshots, plots, discussion) are included in the PDF submission only.

---

## 👤 Author

**Ahmed Megahd**
Master of Science – Computer Science
