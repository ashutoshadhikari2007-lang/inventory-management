# Inventory Management System (Console Application)

A command-line Inventory Management System built in Python using Object-Oriented Programming (OOP) principles. This application allows users to manage product catalogs, update prices and stock levels, track inventory alerts, and perform real-time sales and restocking operations.

---

## Features

- **Product Management**: Add new products with unique IDs, names, prices, categories, and initial quantities.
- **Search & Display**: View full product lists or search for specific products by ID.
- **Stock Tracking**:
  - **Restock Product**: Increase inventory stock for existing products.
  - **Sell Product**: Decrease inventory stock upon sale with validation checks.
  - **Low Stock Alert**: Filter and display items below a specified stock threshold.
  - **Out of Stock Alert**: Quickly identify items that are out of stock.
- **Product Updates**: Modify product price and category independently or together.
- **Product Removal**: Delete items from the inventory by Product ID.

---

## Technical Highlights

- **Object-Oriented Design**: Utilizes `Product` and `Inventory` classes to encapsulate data and behavior.
- **Data Validation**: Prevents duplicate product entries and avoids negative stock values during sales.
- **Interactive CLI**: Menu-driven command-line interface running in an active loop.

---

## Project Structure

---

## Getting Started

### Prerequisites

- Python 3.x installed on your machine.

### Installation & Execution

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/inventory-management-system.git
   cd inventory-management-system
   python inventorymanagementproject.py

