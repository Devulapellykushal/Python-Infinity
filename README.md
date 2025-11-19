# Python Infinity 🐍

A comprehensive Python learning repository covering fundamental concepts, advanced topics, data structures, algorithms, and practical applications. This repository serves as a complete reference guide for Python programming from basics to advanced levels.

## 📚 Table of Contents

- [Overview](#overview)
- [Project Structure](#project-structure)
- [Topics Covered](#topics-covered)
- [Getting Started](#getting-started)
- [Directory Descriptions](#directory-descriptions)
- [Key Features](#key-features)
- [Technologies Used](#technologies-used)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

Python Infinity is an educational repository that contains:
- **Fundamental Python Concepts**: Variables, operators, conditional statements, loops
- **Advanced Programming**: Functions, decorators, generators, OOP concepts
- **Data Structures & Algorithms**: Arrays, linked lists, LeetCode solutions
- **Database Connectivity**: MySQL and Oracle database examples
- **File Operations**: CSV, JSON, Pickle file handling
- **Data Science**: NumPy and Pandas examples
- **Web Development**: FastAPI applications
- **Exception Handling**: Comprehensive error handling examples
- **Multi-threading**: Concurrent programming examples

## 📁 Project Structure

```
Python-Infinity/
├── Chit/                          # Chit Funds Management Application
├── Conditional Statements/         # If-else, match-case examples
├── CSV/                           # CSV data files
├── DataRead/                      # Data reading examples
├── Decorators/                    # Python decorator examples
├── DSA/                           # Data Structures & Algorithms
├── Exception/                     # Exception handling basics
├── Exception Handling/           # Advanced exception handling
├── Files/                         # File operations (CSV, JSON, Pickle)
├── Functions/                     # Function examples (67 files)
├── Generator/                     # Generator functions
├── Loops/                         # For, while loops and comprehensions
├── Modules/                       # Python modules and packages
├── MultiThreading/                # Multi-threading examples
├── MySQL/                         # MySQL database connectivity
├── Numpy/                         # NumPy examples
├── OOPS/                          # Object-Oriented Programming
├── Operators/                     # Python operators
├── Oracle/                        # Oracle database connectivity
├── Packages/                      # Python package examples
├── Pandas/                        # Pandas data analysis
├── SolveMe/                       # Coding challenges (LeetCode, HackerRank)
│   ├── Leet/                      # LeetCode solutions
│   ├── HackerRank/                # HackerRank solutions
│   ├── Patterns/                  # Pattern printing problems
│   └── Probelms/                  # Additional practice problems
├── pythonProject/                 # Project examples
└── zoommy life/                   # Practice files
```

## 📖 Topics Covered

### 1. **Conditional Statements**
   - Simple if statements
   - If-else constructs
   - If-elif-else chains
   - Match-case statements (Python 3.10+)
   - Practical examples: Movie recommendations, digit analysis

### 2. **Operators**
   - Arithmetic operators
   - Assignment operators
   - Relational operators
   - Logical operators
   - Examples: Even/odd, palindrome, vowel detection, circle/rectangle calculations

### 3. **Loops** (58 files)
   - For loops
   - While loops
   - Break and continue statements
   - Nested loops
   - List, dictionary, and set comprehensions
   - Examples: Prime numbers, perfect numbers, digit sum, pattern printing

### 4. **Functions** (67 files)
   - Function definition and calling
   - Positional and keyword arguments
   - Default arguments
   - Variable arguments (*args, **kwargs)
   - Anonymous functions (lambda)
   - Built-in functions: map, filter, reduce
   - Global and local variables
   - Recursive functions

### 5. **Object-Oriented Programming (OOPS)**
   - Classes and objects
   - Constructors (default and parameterized)
   - Instance and class variables
   - Instance and class methods
   - Static methods
   - Inheritance
   - Polymorphism
   - Encapsulation
   - Examples: Account management, Employee system, Student management

### 6. **Exception Handling**
   - Try-except blocks
   - Multiple exception handling
   - Finally clause
   - Custom exceptions
   - Practical examples: ATM system, division operations, name validation

### 7. **File Operations**
   - File reading and writing
   - CSV file operations (read/write)
   - JSON file operations
   - Pickle for object serialization
   - File and folder management
   - Dynamic CSV operations

### 8. **Modules and Packages**
   - Import statements
   - From-import syntax
   - Creating custom modules
   - Package structure
   - Examples: Math operations, temperature conversion, banking modules

### 9. **Advanced Concepts**
   - **Decorators**: Function decorators, class decorators
   - **Generators**: Generator functions and expressions
   - **Multi-threading**: Thread creation, synchronization

### 10. **Database Connectivity**
   - **MySQL**: Connection, CRUD operations, cursor management
   - **Oracle**: Database connectivity and operations

### 11. **Data Science Libraries**
   - **NumPy**: Array operations, mathematical functions
   - **Pandas**: Data manipulation, CSV operations, data analysis

### 12. **Web Development**
   - **FastAPI**: RESTful API development
   - Example: Chit Funds Management System with SQLAlchemy ORM

### 13. **Coding Challenges**
   - **LeetCode Solutions**: 30+ problems solved
     - Two Sum, Reverse Integer, Palindrome, Longest Substring
     - Array manipulation, string processing
   - **HackerRank Solutions**: Multiple problem solutions
   - **Pattern Problems**: Various pattern printing exercises

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/Python-Infinity.git
cd Python-Infinity
```

2. (Optional) Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install required packages (if needed):
```bash
pip install fastapi uvicorn sqlalchemy pymysql pandas numpy
```

### Running Examples

Each directory contains standalone Python scripts. You can run them directly:

```bash
# Example: Run a conditional statement example
python "Conditional Statements/SimpleIfEx1.py"

# Example: Run a function example
python Functions/MapFunsEx1.py

# Example: Run the Chit Funds API
python Chit/chit_funds_app.py
```

## 📂 Directory Descriptions

### **Chit/**
Contains a complete FastAPI-based Chit Funds Management System with:
- User management (Admin, Agents, Members)
- Chit group creation and management
- Payment tracking
- MySQL database integration

### **Conditional Statements/**
Basic to advanced conditional logic examples including if-else, elif, and match-case statements.

### **Functions/**
Comprehensive function examples covering:
- Function definitions and calls
- Arguments (positional, keyword, default, variable)
- Lambda functions
- Built-in functions (map, filter, reduce)
- Scope and global variables

### **Loops/**
Extensive loop examples including:
- For and while loops
- Break and continue statements
- Nested loops
- Comprehensions (list, dict, set)
- Practical applications

### **OOPS/**
Complete object-oriented programming examples:
- Classes and objects
- Inheritance and polymorphism
- Encapsulation
- Static and class methods
- Real-world applications

### **Exception Handling/**
Error handling examples:
- Basic exception handling
- Multiple exception types
- Custom exceptions
- Practical applications (ATM system)

### **Files/**
File operation examples:
- Text file operations
- CSV read/write operations
- JSON serialization/deserialization
- Pickle for object persistence
- File and directory management

### **SolveMe/**
Coding challenge solutions:
- **Leet/**: LeetCode problem solutions with test cases
- **HackerRank/**: HackerRank problem solutions
- **Patterns/**: Pattern printing problems
- **Probelms/**: Additional practice problems

### **MySQL/ & Oracle/**
Database connectivity examples:
- Connection establishment
- CRUD operations
- Query execution
- Transaction management

### **Numpy/ & Pandas/**
Data science examples:
- NumPy array operations
- Pandas data manipulation
- CSV data analysis

## ✨ Key Features

- **Comprehensive Coverage**: From basics to advanced topics
- **Practical Examples**: Real-world applications and use cases
- **Well-Organized**: Topics separated into logical directories
- **Production-Ready Code**: Includes complete applications (Chit Funds System)
- **Coding Challenges**: Solutions to LeetCode and HackerRank problems
- **Database Integration**: Examples with MySQL and Oracle
- **Modern Python**: Uses Python 3.10+ features (match-case)

## 🛠 Technologies Used

- **Python 3.10+**
- **FastAPI**: Web framework for building APIs
- **SQLAlchemy**: ORM for database operations
- **MySQL**: Relational database
- **Oracle**: Database connectivity
- **NumPy**: Numerical computing
- **Pandas**: Data analysis and manipulation
- **Uvicorn**: ASGI server for FastAPI

## 📝 Notes

- Most examples are standalone and can be run independently
- Some examples may require database setup (MySQL/Oracle)
- The Chit Funds application requires MySQL database configuration
- CSV files in the repository are for demonstration purposes
- Virtual environment (`ghibli-venv/`) is excluded from version control

## ⚠️ Security Notice

**Important**: Some files contain hardcoded database credentials for demonstration purposes. Before pushing to a public repository:
- Replace hardcoded credentials with environment variables
- Use `.env` files for local development (already in `.gitignore`)
- Never commit actual production credentials
- Review files in `Chit/` and `MySQL/` directories for sensitive information

## 🤝 Contributing

Contributions are welcome! Please feel free to:
- Add more examples
- Improve existing code
- Fix bugs
- Add documentation
- Suggest new topics

## 📄 License

This project is open source and available for educational purposes.

## 👤 Author

Created as a comprehensive Python learning resource.

---

**Happy Coding! 🚀**

*This repository is continuously updated with new examples and improvements.*

