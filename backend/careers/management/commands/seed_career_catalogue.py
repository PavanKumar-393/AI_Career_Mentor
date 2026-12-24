
from django.core.management.base import BaseCommand
from careers.models import SkillQuestion


from django.db import transaction

from careers.models import CareerDomain, CareerSkill

QUESTIONS = [
    # PYTHON - BEGINNER
    {
        "skill": "Python",
        "level": "beginner",
        "question": "Which keyword is used to define a function in Python?",
        "options": ["func", "def", "function", "define"],
        "correct_option": 1,
        "explanation": "The def keyword defines a function in Python.",
    },
    {
        "skill": "Python",
        "level": "beginner",
        "question": "Which data type stores True or False values?",
        "options": ["int", "str", "bool", "list"],
        "correct_option": 2,
        "explanation": "The bool data type stores True or False.",
    },
    {
        "skill": "Python",
        "level": "beginner",
        "question": "Which symbol starts a single-line comment?",
        "options": ["//", "#", "/*", "--"],
        "correct_option": 1,
        "explanation": "Python comments begin with #.",
    },
    {
        "skill": "Python",
        "level": "beginner",
        "question": "What is the output of 2 ** 3?",
        "options": ["6", "8", "9", "5"],
        "correct_option": 1,
        "explanation": "The ** operator performs exponentiation.",
    },
    {
        "skill": "Python",
        "level": "beginner",
        "question": "Which method adds an item to the end of a list?",
        "options": ["add()", "insert()", "append()", "push()"],
        "correct_option": 2,
        "explanation": "append() adds an item to the end of a list.",
    },
    {
        "skill": "Python",
        "level": "beginner",
        "question": "Which brackets are used to create a tuple?",
        "options": ["[]", "{}", "()", "<>"],
        "correct_option": 2,
        "explanation": "Parentheses are commonly used to create tuples.",
    },
    {
        "skill": "Python",
        "level": "beginner",
        "question": "Which function displays output in Python?",
        "options": ["echo()", "print()", "display()", "show()"],
        "correct_option": 1,
        "explanation": "print() displays output in Python.",
    },
    {
        "skill": "Python",
        "level": "beginner",
        "question": "Which keyword is used for conditional branching?",
        "options": ["if", "for", "def", "import"],
        "correct_option": 0,
        "explanation": "The if keyword executes code based on a condition.",
    },
    {
        "skill": "Python",
        "level": "beginner",
        "question": "Which operator checks equality?",
        "options": ["=", "==", "!=", ":="],
        "correct_option": 1,
        "explanation": "The == operator compares two values for equality.",
    },
    {
        "skill": "Python",
        "level": "beginner",
        "question": "Which function returns the number of items in a list?",
        "options": ["count()", "size()", "len()", "length()"],
        "correct_option": 2,
        "explanation": "len() returns the number of items in a collection.", 
    },

    # PYTHON - INTERMEDIATE
    {
        "skill": "Python",
        "level": "intermediate",
        "question": "What is the purpose of __init__ in a Python class?",
        "options": [
            "Destroy an object",
            "Initialize an object",
            "Import a module",
            "Define a loop"
        ],
        "correct_option": 1,
        "explanation": "__init__ initializes an object's attributes when it is created.",
    },
    {
        "skill": "Python",
        "level": "intermediate",
        "question": "Which keyword handles exceptions?",
        "options": ["catch", "except", "error", "handle"],
        "correct_option": 1,
        "explanation": "The except block handles exceptions raised in a try block.",
    },
    {
        "skill": "Python",
        "level": "intermediate",
        "question": "What does list comprehension create?",
        "options": ["A dictionary only", "A list", "A tuple", "A class"],
        "correct_option": 1,
        "explanation": "List comprehension creates a list from an iterable.",
    },
    {
        "skill": "Python",
        "level": "intermediate",
        "question": "What is the output of len({'a': 1, 'b': 2})?",
        "options": ["1", "2", "3", "Error"],
        "correct_option": 1,
        "explanation": "The dictionary contains two key-value pairs.",
    },
    {
        "skill": "Python",
        "level": "intermediate",
        "question": "Which method returns dictionary keys?",
        "options": ["values()", "items()", "keys()", "get()"],
        "correct_option": 2,
        "explanation": "keys() returns a view of dictionary keys.",
    },
    {
        "skill": "Python",
        "level": "intermediate",
        "question": "What is the purpose of a lambda function?",
        "options": [
            "Create an anonymous function",
            "Create a class",
            "Handle exceptions",
            "Import a package"
        ],
        "correct_option": 0,
        "explanation": "A lambda creates a small anonymous function.",
    },
    {
        "skill": "Python",
        "level": "intermediate",
        "question": "Which statement imports a module?",
        "options": ["include math", "using math", "import math", "require math"],
        "correct_option": 2,
        "explanation": "The import statement loads a module.",
    },
    {
        "skill": "Python",
        "level": "intermediate",
        "question": "What does the with statement commonly manage?",
        "options": [
            "Conditional statements",
            "Context managers",
            "Class inheritance",
            "Loops"
        ],
        "correct_option": 1,
        "explanation": "with uses a context manager to manage setup and cleanup.",
    },
    {
        "skill": "Python",
        "level": "intermediate",
        "question": "What does enumerate() provide in a loop?",
        "options": [
            "Only values",
            "Indexes and values",
            "Only indexes",
            "Sorted values"
        ],
        "correct_option": 1,
        "explanation": "enumerate() yields an index and its corresponding value.",
    },
    {
        "skill": "Python",
        "level": "intermediate",
        "question": "Which concept allows a child class to reuse parent class features?",
        "options": ["Encapsulation", "Inheritance", "Iteration", "Compilation"],
        "correct_option": 1,
        "explanation": "Inheritance allows a class to reuse and extend another class.",
    },

    # PYTHON - ADVANCED
    {
        "skill": "Python",
        "level": "advanced",
        "question": "What does a generator function use to produce values lazily?",
        "options": ["return", "yield", "break", "pass"],
        "correct_option": 1,
        "explanation": "yield produces values lazily and preserves generator state.",
    },
    {
        "skill": "Python",
        "level": "advanced",
        "question": "What is a Python decorator commonly used for?",
        "options": [
            "Modify or extend function behavior",
            "Create database tables",
            "Define loops",
            "Install packages"
        ],
        "correct_option": 0,
        "explanation": "Decorators wrap functions to extend or modify their behavior.",
    },
    {
        "skill": "Python",
        "level": "advanced",
        "question": "What does the Global Interpreter Lock (GIL) traditionally protect in CPython?",
        "options": [
            "Database transactions",
            "Access to Python objects during bytecode execution",
            "Network connections",
            "File permissions"
        ],
        "correct_option": 1,
        "explanation": "The traditional CPython GIL allows only one thread at a time to execute Python bytecode in an interpreter.",
    },
    {
        "skill": "Python",
        "level": "advanced",
        "question": "Which method is used to customize object creation?",
        "options": ["__init__", "__new__", "__call__", "__str__"],
        "correct_option": 1,
        "explanation": "__new__ creates an instance before __init__ initializes it.",
    },
    {
        "skill": "Python",
        "level": "advanced",
        "question": "What is a closure?",
        "options": [
            "A function retaining access to enclosing scope variables",
            "A closed file",
            "A class without methods",
            "A type of loop"
        ],
        "correct_option": 0,
        "explanation": "A closure retains access to variables from its enclosing scope.",
    },
    {
        "skill": "Python",
        "level": "advanced",
        "question": "Which module supports asynchronous programming?",
        "options": ["asyncio", "threading_only", "random", "pickle"],
        "correct_option": 0,
        "explanation": "asyncio provides infrastructure for asynchronous I/O and concurrency.",
    },
    {
        "skill": "Python",
        "level": "advanced",
        "question": "What does functools.lru_cache provide?",
        "options": [
            "Automatic retries",
            "Memoization of function results",
            "Thread synchronization",
            "File compression"
        ],
        "correct_option": 1,
        "explanation": "lru_cache caches function results to avoid repeated computation.",
    },
    {
        "skill": "Python",
        "level": "advanced",
        "question": "What is the purpose of a metaclass?",
        "options": [
            "Control class creation",
            "Manage list sorting",
            "Handle HTTP requests",
            "Create generators"
        ],
        "correct_option": 0,
        "explanation": "Metaclasses customize how classes are created.",
    },
    {
        "skill": "Python",
        "level": "advanced",
        "question": "What does the descriptor protocol use?",
        "options": [
            "__get__, __set__, and __delete__",
            "__start__ and __stop__",
            "__open__ and __close__",
            "__read__ and __write__"
        ],
        "correct_option": 0,
        "explanation": "Descriptors customize attribute access using these methods.",
    },
    {
        "skill": "Python",
        "level": "advanced",
        "question": "What is the main purpose of context managers?",
        "options": [
            "Manage resource setup and cleanup",
            "Create inheritance",
            "Sort dictionaries",
            "Compile Python code"
        ],
        "correct_option": 0,
        "explanation": "Context managers reliably manage resources such as files and locks.",
    },


    # JAVA - BEGINNER
    {
        "skill": "Java",
        "level": "beginner",
        "question": "Which keyword is used to define a class in Java?",
        "options": ["class", "define", "struct", "object"],
        "correct_option": 0,
        "explanation": "The class keyword defines a class in Java.",
    },
    {
        "skill": "Java",
        "level": "beginner",
        "question": "Which method is the entry point of a Java application?",
        "options": ["start()", "run()", "main()", "execute()"],
        "correct_option": 2,
        "explanation": "The main method is the standard entry point of a Java application.",
    },
    {
        "skill": "Java",
        "level": "beginner",
        "question": "Which data type stores whole numbers?",
        "options": ["float", "int", "char", "boolean"],
        "correct_option": 1,
        "explanation": "The int type stores integer values.",
    },
    {
        "skill": "Java",
        "level": "beginner",
        "question": "Which keyword creates an object in Java?",
        "options": ["class", "this", "new", "create"],
        "correct_option": 2,
        "explanation": "The new keyword creates an object.",
    },
    {
        "skill": "Java",
        "level": "beginner",
        "question": "Which symbol terminates most Java statements?",
        "options": [".", ":", ";", ","],
        "correct_option": 2,
        "explanation": "Most Java statements end with a semicolon.",
    },
    {
        "skill": "Java",
        "level": "beginner",
        "question": "Which keyword declares a constant variable?",
        "options": ["static", "final", "const", "fixed"],
        "correct_option": 1,
        "explanation": "The final keyword prevents reassignment of a variable.",
    },
    {
        "skill": "Java",
        "level": "beginner",
        "question": "Which operator checks equality between primitive values?",
        "options": ["=", "==", "===", "!="],
        "correct_option": 1,
        "explanation": "The == operator compares primitive values for equality.",
    },
    {
        "skill": "Java",
        "level": "beginner",
        "question": "Which type stores a single character?",
        "options": ["String", "char", "int", "byte"],
        "correct_option": 1,
        "explanation": "The char type stores a single character.",
    },
    {
        "skill": "Java",
        "level": "beginner",
        "question": "Which loop executes while a condition remains true?",
        "options": ["while", "switch", "class", "import"],
        "correct_option": 0,
        "explanation": "A while loop repeats while its condition is true.",
    },
    {
        "skill": "Java",
        "level": "beginner",
        "question": "Which package is automatically imported in Java?",
        "options": ["java.util", "java.io", "java.lang", "java.sql"],
        "correct_option": 2,
        "explanation": "The java.lang package is automatically imported.", 
    },

    # JAVA - INTERMEDIATE
    {
        "skill": "Java",
        "level": "intermediate",
        "question": "What is method overloading?",
        "options": [
            "Methods with the same name but different parameter lists",
            "Replacing a parent method",
            "Creating multiple classes",
            "Calling a method recursively"
        ],
        "correct_option": 0,
        "explanation": "Overloading allows methods to share a name with different parameter lists.",
    },
    {
        "skill": "Java",
        "level": "intermediate",
        "question": "Which keyword is used to inherit a class?",
        "options": ["implements", "extends", "inherits", "super"],
        "correct_option": 1,
        "explanation": "The extends keyword establishes class inheritance.",
    },
    {
        "skill": "Java",
        "level": "intermediate",
        "question": "Which interface represents a collection of unique elements?",
        "options": ["List", "Set", "Queue", "Map"],
        "correct_option": 1,
        "explanation": "Set does not allow duplicate elements.",
    },
    {
        "skill": "Java",
        "level": "intermediate",
        "question": "What is the purpose of the super keyword?",
        "options": [
            "Access parent class members",
            "Create a new thread",
            "Declare a constant",
            "Import a package"
        ],
        "correct_option": 0,
        "explanation": "super refers to members of the immediate parent class.",
    },
    {
        "skill": "Java",
        "level": "intermediate",
        "question": "Which block normally executes whether an exception occurs or not?",
        "options": ["try", "catch", "finally", "throw"],
        "correct_option": 2,
        "explanation": "The finally block normally executes after try and catch.",
    },
    {
        "skill": "Java",
        "level": "intermediate",
        "question": "Which collection stores key-value pairs?",
        "options": ["ArrayList", "HashMap", "HashSet", "LinkedList"],
        "correct_option": 1,
        "explanation": "HashMap stores mappings between keys and values.",
    },
    {
        "skill": "Java",
        "level": "intermediate",
        "question": "What is method overriding?",
        "options": [
            "Defining a method with a different name",
            "Providing a subclass implementation of an inherited method",
            "Creating two constructors",
            "Making a method private"
        ],
        "correct_option": 1,
        "explanation": "Overriding provides a subclass-specific implementation of an inherited method.",
    },
    {
        "skill": "Java",
        "level": "intermediate",
        "question": "Which keyword prevents a method from being overridden?",
        "options": ["static", "final", "private", "abstract"],
        "correct_option": 1,
        "explanation": "A final method cannot be overridden by subclasses.",
    },
    {
        "skill": "Java",
        "level": "intermediate",
        "question": "Which interface is commonly used to define a task for a thread?",
        "options": ["Runnable", "Serializable", "Comparable", "Cloneable"],
        "correct_option": 0,
        "explanation": "Runnable defines a task through its run() method.",
    },
    {
        "skill": "Java",
        "level": "intermediate",
        "question": "What does the static keyword indicate for a class member?",
        "options": [
            "It belongs to the class rather than individual instances",
            "It cannot be accessed",
            "It is always immutable",
            "It creates a new object"
        ],
        "correct_option": 0,
        "explanation": "Static members belong to the class itself.",
    },

    # JAVA - ADVANCED
    {
        "skill": "Java",
        "level": "advanced",
        "question": "What is type erasure in Java generics?",
        "options": [
            "Generic type information is mostly removed during compilation",
            "Objects are deleted automatically",
            "Classes lose their methods",
            "Interfaces become abstract classes"
        ],
        "correct_option": 0,
        "explanation": "Java implements generics using type erasure.",
    },
    {
        "skill": "Java",
        "level": "advanced",
        "question": "What does the volatile keyword guarantee?",
        "options": [
            "Atomicity of all operations",
            "Visibility of updates across threads",
            "Automatic thread termination",
            "Object immutability"
        ],
        "correct_option": 1,
        "explanation": "Volatile provides visibility and ordering guarantees, but not atomicity for compound operations.",
    },
    {
        "skill": "Java",
        "level": "advanced",
        "question": "Which interface supports explicit locking?",
        "options": ["Lock", "Runnable", "Iterator", "Serializable"],
        "correct_option": 0,
        "explanation": "The Lock interface provides explicit lock and unlock operations.",
    },
    {
        "skill": "Java",
        "level": "advanced",
        "question": "What is the purpose of the ForkJoinPool?",
        "options": [
            "Manage recursive parallel tasks",
            "Manage database schemas",
            "Compile source code",
            "Handle HTTP sessions"
        ],
        "correct_option": 0,
        "explanation": "ForkJoinPool supports parallel tasks using work-stealing.",
    },
    {
        "skill": "Java",
        "level": "advanced",
        "question": "Which approach helps make a class immutable?",
        "options": [
            "Public mutable fields",
            "Private final fields and no mutators",
            "Static mutable fields",
            "Public setters"
        ],
        "correct_option": 1,
        "explanation": "Private final fields and controlled construction help maintain immutability.",
    },
    {
        "skill": "Java",
        "level": "advanced",
        "question": "What is a functional interface?",
        "options": [
            "An interface with exactly one abstract method",
            "An interface with no methods",
            "A class with one constructor",
            "An interface with only static methods"
        ],
        "correct_option": 0,
        "explanation": "A functional interface has exactly one abstract method and supports lambda expressions.",
    },
    {
        "skill": "Java",
        "level": "advanced",
        "question": "Which Java feature supports processing data declaratively?",
        "options": ["Streams API", "JDBC only", "Reflection only", "Serialization"],
        "correct_option": 0,
        "explanation": "The Streams API supports declarative operations on data sequences.",
    },
    {
        "skill": "Java",
        "level": "advanced",
        "question": "What does CompletableFuture support?",
        "options": [
            "Asynchronous computation composition",
            "Database table creation",
            "Class inheritance",
            "Memory allocation only"
        ],
        "correct_option": 0,
        "explanation": "CompletableFuture supports asynchronous computation and chaining.",
    },
    {
        "skill": "Java",
        "level": "advanced",
        "question": "What is reflection used for?",
        "options": [
            "Inspecting classes and members at runtime",
            "Sorting arrays",
            "Creating loops",
            "Managing database transactions"
        ],
        "correct_option": 0,
        "explanation": "Reflection allows inspection and interaction with class metadata at runtime.",
    },
    {
        "skill": "Java",
        "level": "advanced",
        "question": "Which garbage collector is designed for low-latency applications?",
        "options": ["Serial GC only", "Z Garbage Collector (ZGC)", "No garbage collector", "Manual GC"],
        "correct_option": 1,
        "explanation": "ZGC is designed to provide very low pause times.",
    },



        # SQL - BEGINNER
    {
        "skill": "SQL",
        "level": "beginner",
        "question": "What does SQL stand for?",
        "options": ["Structured Query Language", "Simple Query Language", "Standard Question Language", "Sequential Query Logic"],
        "correct_option": 0,
        "explanation": "SQL stands for Structured Query Language.",
    },
    {
        "skill": "SQL",
        "level": "beginner",
        "question": "Which SQL statement retrieves data from a table?",
        "options": ["GET", "SELECT", "FETCH", "READ"],
        "correct_option": 1,
        "explanation": "SELECT retrieves data from database tables.",
    },
    {
        "skill": "SQL",
        "level": "beginner",
        "question": "Which clause filters records in a query?",
        "options": ["ORDER BY", "GROUP BY", "WHERE", "SELECT"],
        "correct_option": 2,
        "explanation": "WHERE filters rows based on specified conditions.",
    },
    {
        "skill": "SQL",
        "level": "beginner",
        "question": "Which statement inserts a new record?",
        "options": ["ADD", "INSERT INTO", "UPDATE", "CREATE"],
        "correct_option": 1,
        "explanation": "INSERT INTO adds new records to a table.",
    },
    {
        "skill": "SQL",
        "level": "beginner",
        "question": "Which command changes existing records?",
        "options": ["CHANGE", "MODIFY", "UPDATE", "ALTER"],
        "correct_option": 2,
        "explanation": "UPDATE modifies existing rows.",
    },
    {
        "skill": "SQL",
        "level": "beginner",
        "question": "Which command removes records from a table?",
        "options": ["DELETE", "REMOVE", "DROP", "CLEAR"],
        "correct_option": 0,
        "explanation": "DELETE removes selected rows from a table.",
    },
    {
        "skill": "SQL",
        "level": "beginner",
        "question": "Which key uniquely identifies each row?",
        "options": ["Foreign key", "Primary key", "Alternate key", "Default key"],
        "correct_option": 1,
        "explanation": "A primary key uniquely identifies each record.",
    },
    {
        "skill": "SQL",
        "level": "beginner",
        "question": "Which clause sorts query results?",
        "options": ["SORT", "GROUP BY", "ORDER BY", "ARRANGE"],
        "correct_option": 2,
        "explanation": "ORDER BY sorts results in ascending or descending order.",
    },
    {
        "skill": "SQL",
        "level": "beginner",
        "question": "Which function counts rows?",
        "options": ["SUM()", "COUNT()", "TOTAL()", "NUMBER()"],
        "correct_option": 1,
        "explanation": "COUNT() returns the number of rows matching a condition.",
    },
    {
        "skill": "SQL",
        "level": "beginner",
        "question": "Which operator checks whether a value matches a pattern?",
        "options": ["LIKE", "MATCH", "EQUAL", "PATTERN"],
        "correct_option": 0,
        "explanation": "LIKE performs pattern matching using wildcards.",
    },

    # SQL - INTERMEDIATE
    {
        "skill": "SQL",
        "level": "intermediate",
        "question": "Which JOIN returns only matching rows from both tables?",
        "options": ["LEFT JOIN", "RIGHT JOIN", "INNER JOIN", "FULL JOIN"],
        "correct_option": 2,
        "explanation": "INNER JOIN returns rows with matching values in both tables.",
    },
    {
        "skill": "SQL",
        "level": "intermediate",
        "question": "Which clause groups rows with identical values?",
        "options": ["ORDER BY", "GROUP BY", "WHERE", "DISTINCT"],
        "correct_option": 1,
        "explanation": "GROUP BY groups rows for aggregate calculations.",
    },
    {
        "skill": "SQL",
        "level": "intermediate",
        "question": "Which clause filters grouped results?",
        "options": ["WHERE", "HAVING", "ORDER BY", "LIMIT"],
        "correct_option": 1,
        "explanation": "HAVING filters groups after aggregation.",
    },
    {
        "skill": "SQL",
        "level": "intermediate",
        "question": "What does a foreign key do?",
        "options": ["Uniquely identifies every database", "Links related tables", "Sorts records", "Deletes duplicate rows"],
        "correct_option": 1,
        "explanation": "A foreign key establishes a relationship with a key in another table.",
    },
    {
        "skill": "SQL",
        "level": "intermediate",
        "question": "Which constraint prevents NULL values?",
        "options": ["UNIQUE", "CHECK", "NOT NULL", "DEFAULT"],
        "correct_option": 2,
        "explanation": "NOT NULL requires a column to contain a non-NULL value.",
    },
    {
        "skill": "SQL",
        "level": "intermediate",
        "question": "Which function calculates the average?",
        "options": ["MEAN()", "AVG()", "AVERAGE()", "MID()"],
        "correct_option": 1,
        "explanation": "AVG() calculates the average of numeric values.",
    },
    {
        "skill": "SQL",
        "level": "intermediate",
        "question": "What does DISTINCT do?",
        "options": ["Sorts records", "Removes duplicate result rows", "Deletes table records", "Joins tables"],
        "correct_option": 1,
        "explanation": "DISTINCT returns unique result rows.",
    },
    {
        "skill": "SQL",
        "level": "intermediate",
        "question": "Which command creates a new table?",
        "options": ["MAKE TABLE", "NEW TABLE", "CREATE TABLE", "INSERT TABLE"],
        "correct_option": 2,
        "explanation": "CREATE TABLE defines a new database table.",
    },
    {
        "skill": "SQL",
        "level": "intermediate",
        "question": "Which JOIN returns all rows from the left table and matching rows from the right?",
        "options": ["INNER JOIN", "LEFT JOIN", "CROSS JOIN", "SELF JOIN"],
        "correct_option": 1,
        "explanation": "LEFT JOIN preserves all rows from the left table.",
    },
    {
        "skill": "SQL",
        "level": "intermediate",
        "question": "What is an index mainly used for?",
        "options": ["Improving data retrieval speed", "Deleting records", "Encrypting columns", "Creating users"],
        "correct_option": 0,
        "explanation": "Indexes can improve query performance by speeding up lookups.",
    },

    # SQL - ADVANCED
    {
        "skill": "SQL",
        "level": "advanced",
        "question": "What does ACID stand for in database transactions?",
        "options": ["Atomicity, Consistency, Isolation, Durability", "Access, Control, Integrity, Data", "Accuracy, Consistency, Indexing, Durability", "Atomicity, Connection, Isolation, Database"],
        "correct_option": 0,
        "explanation": "ACID describes four key transaction properties.",
    },
    {
        "skill": "SQL",
        "level": "advanced",
        "question": "What is database normalization?",
        "options": ["Increasing duplicate data", "Organizing data to reduce redundancy", "Encrypting database tables", "Combining every table into one"],
        "correct_option": 1,
        "explanation": "Normalization organizes relational data to reduce redundancy and anomalies.",
    },
    {
        "skill": "SQL",
        "level": "advanced",
        "question": "What is a database transaction?",
        "options": ["A group of operations treated as one logical unit", "A database backup", "A table index", "A user account"],
        "correct_option": 0,
        "explanation": "A transaction groups operations that should succeed or fail as a unit.",
    },
    {
        "skill": "SQL",
        "level": "advanced",
        "question": "Which SQL feature allows a query to reference its own result?",
        "options": ["Recursive CTE", "Simple index", "Foreign key", "Default constraint"],
        "correct_option": 0,
        "explanation": "A recursive common table expression can reference itself.",
    },
    {
        "skill": "SQL",
        "level": "advanced",
        "question": "What is a deadlock?",
        "options": ["A missing table", "Transactions waiting indefinitely for each other's resources", "A deleted database", "A failed SELECT statement"],
        "correct_option": 1,
        "explanation": "A deadlock occurs when transactions wait on resources held by each other.",
    },
    {
        "skill": "SQL",
        "level": "advanced",
        "question": "What is the purpose of EXPLAIN in SQL?",
        "options": ["Delete a query", "Show the query execution plan", "Create a database", "Rename a column"],
        "correct_option": 1,
        "explanation": "EXPLAIN helps inspect how the database plans to execute a query.",
    },
    {
        "skill": "SQL",
        "level": "advanced",
        "question": "Which window function assigns a unique sequential number to rows?",
        "options": ["RANK()", "DENSE_RANK()", "ROW_NUMBER()", "COUNT()"],
        "correct_option": 2,
        "explanation": "ROW_NUMBER() assigns a sequential number within a window.",
    },
    {
        "skill": "SQL",
        "level": "advanced",
        "question": "What is a correlated subquery?",
        "options": ["A subquery that references columns from the outer query", "A query without conditions", "A query that creates a table", "A query that always returns one row"],
        "correct_option": 0,
        "explanation": "A correlated subquery depends on values from the outer query.",
    },
    {
        "skill": "SQL",
        "level": "advanced",
        "question": "What does database isolation control?",
        "options": ["How concurrent transactions interact", "How tables are named", "How users log in", "How columns are formatted"],
        "correct_option": 0,
        "explanation": "Isolation controls the visibility and interaction of concurrent transactions.",
    },
    {
        "skill": "SQL",
        "level": "advanced",
        "question": "What is a composite index?",
        "options": ["An index on multiple columns", "An index on no columns", "A backup of an index", "A temporary table"],
        "correct_option": 0,
        "explanation": "A composite index contains more than one column.",
    },


        # DJANGO - BEGINNER
    {
        "skill": "Django",
        "level": "beginner",
        "question": "What is Django?",
        "options": ["Python web framework", "JavaScript library", "Database", "Operating system"],
        "correct_option": 0,
        "explanation": "Django is a high-level Python web framework.",
    },
    {
        "skill": "Django",
        "level": "beginner",
        "question": "Which command creates a new Django project?",
        "options": ["django start", "django-admin startproject", "python createproject", "django new"],
        "correct_option": 1,
        "explanation": "django-admin startproject creates a Django project.",
    },
    {
        "skill": "Django",
        "level": "beginner",
        "question": "Which command starts the Django development server?",
        "options": ["python manage.py runserver", "python manage.py start", "django run", "python server.py"],
        "correct_option": 0,
        "explanation": "The runserver command starts Django's development server.",
    },
    {
        "skill": "Django",
        "level": "beginner",
        "question": "Which file commonly contains Django application models?",
        "options": ["views.py", "models.py", "urls.py", "admin.py"],
        "correct_option": 1,
        "explanation": "models.py defines the application's database models.",
    },
    {
        "skill": "Django",
        "level": "beginner",
        "question": "Which file maps URL patterns to views?",
        "options": ["settings.py", "models.py", "urls.py", "apps.py"],
        "correct_option": 2,
        "explanation": "urls.py contains URL routing patterns.",
    },
    {
        "skill": "Django",
        "level": "beginner",
        "question": "Which command creates migration files?",
        "options": ["python manage.py migrate", "python manage.py makemigrations", "python manage.py create", "python manage.py sync"],
        "correct_option": 1,
        "explanation": "makemigrations generates migration files from model changes.",
    },
    {
        "skill": "Django",
        "level": "beginner",
        "question": "Which command applies migrations to the database?",
        "options": ["python manage.py migrate", "python manage.py makemigrations", "python manage.py update", "python manage.py install"],
        "correct_option": 0,
        "explanation": "migrate applies pending database migrations.",
    },
    {
        "skill": "Django",
        "level": "beginner",
        "question": "Which Django component handles incoming requests and returns responses?",
        "options": ["Model", "View", "Migration", "Admin"],
        "correct_option": 1,
        "explanation": "Views process requests and return responses.",
    },
    {
        "skill": "Django",
        "level": "beginner",
        "question": "Which command creates an administrator account?",
        "options": ["python manage.py createadmin", "python manage.py superuser", "python manage.py createsuperuser", "python manage.py admin"],
        "correct_option": 2,
        "explanation": "createsuperuser creates a Django administrator account.",
    },
    {
        "skill": "Django",
        "level": "beginner",
        "question": "Which file is commonly used to register models in Django Admin?",
        "options": ["admin.py", "views.py", "tests.py", "urls.py"],
        "correct_option": 0,
        "explanation": "admin.py registers models for the Django administration site.",
    },

    # DJANGO - INTERMEDIATE
    {
        "skill": "Django",
        "level": "intermediate",
        "question": "What does ORM stand for?",
        "options": ["Object Relational Mapping", "Online Request Manager", "Object Response Method", "Operational Record Management"],
        "correct_option": 0,
        "explanation": "ORM maps Python objects to relational database records.",
    },
    {
        "skill": "Django",
        "level": "intermediate",
        "question": "Which method retrieves a single object matching a query?",
        "options": ["filter()", "get()", "all()", "create()"],
        "correct_option": 1,
        "explanation": "get() retrieves one matching object and raises an exception if the result is not exactly one.",
    },
    {
        "skill": "Django",
        "level": "intermediate",
        "question": "What does QuerySet.filter() return?",
        "options": ["A single model object", "A filtered QuerySet", "A database connection", "A URL pattern"],
        "correct_option": 1,
        "explanation": "filter() returns a QuerySet containing matching records.",
    },
    {
        "skill": "Django",
        "level": "intermediate",
        "question": "Which decorator restricts a view to authenticated users?",
        "options": ["@login_required", "@csrf_exempt", "@staticmethod", "@admin_only"],
        "correct_option": 0,
        "explanation": "@login_required redirects unauthenticated users to the login page.",
    },
    {
        "skill": "Django",
        "level": "intermediate",
        "question": "What is Django middleware?",
        "options": ["A database table", "A request and response processing layer", "A template language", "A model field"],
        "correct_option": 1,
        "explanation": "Middleware processes requests and responses globally in the Django request-response cycle.",
    },
    {
        "skill": "Django",
        "level": "intermediate",
        "question": "Which template syntax displays a variable?",
        "options": ["{% variable %}", "{{ variable }}", "<%= variable %>", "[[ variable ]]"],
        "correct_option": 1,
        "explanation": "Django templates use double curly braces to display variables.",
    },
    {
        "skill": "Django",
        "level": "intermediate",
        "question": "What is the purpose of csrf_token in a Django form?",
        "options": ["Encrypt passwords", "Help protect against CSRF attacks", "Create database tables", "Validate email addresses"],
        "correct_option": 1,
        "explanation": "The CSRF token helps protect forms against cross-site request forgery.",
    },
    {
        "skill": "Django",
        "level": "intermediate",
        "question": "Which relationship represents many records related to one record?",
        "options": ["OneToOneField", "ForeignKey", "ManyToManyField", "GenericIPAddressField"],
        "correct_option": 1,
        "explanation": "ForeignKey represents a many-to-one relationship.",
    },
    {
        "skill": "Django",
        "level": "intermediate",
        "question": "What does select_related() help optimize?",
        "options": ["Foreign-key and one-to-one related object queries", "Static files", "Template rendering only", "URL matching"],
        "correct_option": 0,
        "explanation": "select_related() uses SQL joins to fetch related single-valued objects efficiently.",
    },
    {
        "skill": "Django",
        "level": "intermediate",
        "question": "Where are installed Django applications usually listed?",
        "options": ["urls.py", "settings.py", "models.py", "manage.py"],
        "correct_option": 1,
        "explanation": "Applications are registered in INSTALLED_APPS in settings.py.",
    },

    # DJANGO - ADVANCED
    {
        "skill": "Django",
        "level": "advanced",
        "question": "What is the purpose of transaction.atomic()?",
        "options": ["Run database operations as an atomic transaction", "Create a new database", "Start a background thread", "Cache a template"],
        "correct_option": 0,
        "explanation": "transaction.atomic() ensures grouped database operations commit together or roll back on failure.",
    },
    {
        "skill": "Django",
        "level": "advanced",
        "question": "What does prefetch_related() optimize?",
        "options": ["Many-to-many and reverse relationships", "URL resolution", "Password hashing", "Static file compression"],
        "correct_option": 0,
        "explanation": "prefetch_related() retrieves related objects in separate queries and joins them in Python.",
    },
    {
        "skill": "Django",
        "level": "advanced",
        "question": "What is the purpose of a custom Django manager?",
        "options": ["Define reusable table-level query methods", "Design HTML templates", "Configure browser storage", "Create URL patterns"],
        "correct_option": 0,
        "explanation": "Custom managers provide reusable query operations for a model.",
    },
    {
        "skill": "Django",
        "level": "advanced",
        "question": "What does QuerySet.defer() do?",
        "options": ["Immediately deletes a record", "Avoids loading specified fields initially", "Creates a database index", "Locks every database row"],
        "correct_option": 1,
        "explanation": "defer() postpones loading selected model fields until they are accessed.",
    },
    {
        "skill": "Django",
        "level": "advanced",
        "question": "What is a Django signal?",
        "options": ["A mechanism for notifying receivers when certain events occur", "A database password", "A URL converter", "A template filter"],
        "correct_option": 0,
        "explanation": "Signals allow decoupled applications to respond to specific events.",
    },
    {
        "skill": "Django",
        "level": "advanced",
        "question": "What does Django's on_delete=models.CASCADE do?",
        "options": ["Prevents deletion", "Deletes related objects when the referenced object is deleted", "Changes the primary key", "Archives the database"],
        "correct_option": 1,
        "explanation": "CASCADE propagates deletion to related objects.",
    },
    {
        "skill": "Django",
        "level": "advanced",
        "question": "What is the purpose of Django's cache framework?",
        "options": ["Store reusable results to reduce repeated work", "Replace database migrations", "Generate model classes", "Manage URL routing"],
        "correct_option": 0,
        "explanation": "Caching stores reusable data to improve application performance.",
    },
    {
        "skill": "Django",
        "level": "advanced",
        "question": "What does a database migration represent?",
        "options": ["A versioned change to the database schema", "A browser request", "A user login", "A template inheritance rule"],
        "correct_option": 0,
        "explanation": "Migrations track and apply changes to database schema over time.",
    },
    {
        "skill": "Django",
        "level": "advanced",
        "question": "Why should Django's DEBUG setting be False in production?",
        "options": ["To expose detailed tracebacks", "To avoid exposing sensitive debugging information", "To disable authentication", "To remove database indexes"],
        "correct_option": 1,
        "explanation": "Production debugging pages can expose sensitive application details.",
    },
    {
        "skill": "Django",
        "level": "advanced",
        "question": "What is the purpose of Django REST Framework serializers?",
        "options": ["Convert complex data to and from representations such as JSON", "Create CSS styles", "Manage operating system processes", "Configure DNS"],
        "correct_option": 0,
        "explanation": "Serializers convert complex data into representations and validate incoming data.",
    },


        # JAVASCRIPT - BEGINNER
    {
        "skill": "JavaScript",
        "level": "beginner",
        "question": "Which keyword declares a block-scoped variable that can be reassigned?",
        "options": ["const", "let", "static", "final"],
        "correct_option": 1,
        "explanation": "let declares a block-scoped variable that can be reassigned.",
    },
    {
        "skill": "JavaScript",
        "level": "beginner",
        "question": "Which keyword declares a variable that cannot be reassigned?",
        "options": ["var", "let", "const", "static"],
        "correct_option": 2,
        "explanation": "const prevents reassignment of the variable binding.",
    },
    {
        "skill": "JavaScript",
        "level": "beginner",
        "question": "Which symbol is used for a single-line comment?",
        "options": ["<!-- -->", "//", "**", "##"],
        "correct_option": 1,
        "explanation": "Double forward slashes start a single-line JavaScript comment.",
    },
    {
        "skill": "JavaScript",
        "level": "beginner",
        "question": "Which function displays a message in the browser console?",
        "options": ["print()", "console.log()", "display()", "show()"],
        "correct_option": 1,
        "explanation": "console.log() writes output to the browser console.",
    },
    {
        "skill": "JavaScript",
        "level": "beginner",
        "question": "Which data type represents true or false?",
        "options": ["String", "Number", "Boolean", "Object"],
        "correct_option": 2,
        "explanation": "Boolean represents logical true or false values.",
    },
    {
        "skill": "JavaScript",
        "level": "beginner",
        "question": "Which operator checks both value and type equality?",
        "options": ["=", "==", "===", "!="],
        "correct_option": 2,
        "explanation": "The strict equality operator compares both value and type.",
    },
    {
        "skill": "JavaScript",
        "level": "beginner",
        "question": "Which method adds an element to the end of an array?",
        "options": ["push()", "pop()", "shift()", "unshift()"],
        "correct_option": 0,
        "explanation": "push() appends one or more elements to an array.",
    },
    {
        "skill": "JavaScript",
        "level": "beginner",
        "question": "Which method converts a JSON string into a JavaScript object?",
        "options": ["JSON.stringify()", "JSON.parse()", "JSON.convert()", "JSON.object()"],
        "correct_option": 1,
        "explanation": "JSON.parse() parses a JSON string into a JavaScript value.",
    },
    {
        "skill": "JavaScript",
        "level": "beginner",
        "question": "Which statement is used to execute code conditionally?",
        "options": ["repeat", "if", "import", "define"],
        "correct_option": 1,
        "explanation": "The if statement executes code when its condition is true.",
    },
    {
        "skill": "JavaScript",
        "level": "beginner",
        "question": "Which method selects an HTML element by its ID?",
        "options": ["document.getElementById()", "document.getElementsByClass()", "document.selectID()", "window.getID()"],
        "correct_option": 0,
        "explanation": "getElementById() retrieves an element using its ID.",
    },

    # JAVASCRIPT - INTERMEDIATE
    {
        "skill": "JavaScript",
        "level": "intermediate",
        "question": "What is a closure in JavaScript?",
        "options": ["A function with access to its lexical scope", "A method that closes a browser", "A type of loop", "A CSS property"],
        "correct_option": 0,
        "explanation": "A closure retains access to variables from its lexical scope.",
    },
    {
        "skill": "JavaScript",
        "level": "intermediate",
        "question": "What does the map() method return?",
        "options": ["The original array only", "A new array containing transformed elements", "A single number", "An object"],
        "correct_option": 1,
        "explanation": "map() creates a new array from the results of calling a function on each element.",
    },
    {
        "skill": "JavaScript",
        "level": "intermediate",
        "question": "What is the purpose of filter()?",
        "options": ["Sort array elements", "Create an array of elements that pass a condition", "Modify every element", "Remove the last element"],
        "correct_option": 1,
        "explanation": "filter() returns a new array containing elements that satisfy a condition.",
    },
    {
        "skill": "JavaScript",
        "level": "intermediate",
        "question": "What does the spread operator look like?",
        "options": ["**", "...", "&&", "=>"],
        "correct_option": 1,
        "explanation": "Three dots (...) expand iterable elements or object properties.",
    },
    {
        "skill": "JavaScript",
        "level": "intermediate",
        "question": "Which syntax defines an arrow function?",
        "options": ["function =>", "->", "() =>", "::"],
        "correct_option": 2,
        "explanation": "Arrow functions use the => syntax.",
    },
    {
        "skill": "JavaScript",
        "level": "intermediate",
        "question": "What does Promise.all() do?",
        "options": ["Waits for all promises to fulfill or one to reject", "Runs only the first promise", "Cancels all promises", "Converts promises to strings"],
        "correct_option": 0,
        "explanation": "Promise.all() fulfills when all input promises fulfill and rejects if one rejects.",
    },
    {
        "skill": "JavaScript",
        "level": "intermediate",
        "question": "Which keyword pauses execution inside an async function until a promise settles?",
        "options": ["defer", "await", "pause", "yield"],
        "correct_option": 1,
        "explanation": "await pauses the async function until the awaited promise settles.",
    },
    {
        "skill": "JavaScript",
        "level": "intermediate",
        "question": "What is event bubbling?",
        "options": ["An event propagating from a child element toward its ancestors", "An event running only once", "An event being deleted", "An event moving from the browser to the server"],
        "correct_option": 0,
        "explanation": "During bubbling, an event propagates from the target through ancestor elements.",
    },
    {
        "skill": "JavaScript",
        "level": "intermediate",
        "question": "What does destructuring allow?",
        "options": ["Extract values from arrays or properties from objects", "Delete variables", "Create classes automatically", "Convert JavaScript to CSS"],
        "correct_option": 0,
        "explanation": "Destructuring extracts values into variables from arrays and objects.",
    },
    {
        "skill": "JavaScript",
        "level": "intermediate",
        "question": "Which method converts an object into a JSON string?",
        "options": ["JSON.parse()", "JSON.stringify()", "JSON.object()", "JSON.toArray()"],
        "correct_option": 1,
        "explanation": "JSON.stringify() serializes a JavaScript value into a JSON string.",
    },

    # JAVASCRIPT - ADVANCED
    {
        "skill": "JavaScript",
        "level": "advanced",
        "question": "What is the JavaScript event loop responsible for?",
        "options": ["Managing asynchronous callbacks and task execution", "Compiling CSS", "Creating database tables", "Rendering images only"],
        "correct_option": 0,
        "explanation": "The event loop coordinates the call stack with queued asynchronous tasks.",
    },
    {
        "skill": "JavaScript",
        "level": "advanced",
        "question": "What is the Temporal Dead Zone?",
        "options": ["The period before let or const declarations are initialized", "A browser cache", "A function execution limit", "A JavaScript module"],
        "correct_option": 0,
        "explanation": "Accessing let or const bindings before initialization causes a ReferenceError.",
    },
    {
        "skill": "JavaScript",
        "level": "advanced",
        "question": "What is prototypal inheritance?",
        "options": ["Objects inheriting properties through their prototype chain", "Classes inheriting CSS styles", "Functions copying source code", "Variables sharing memory automatically"],
        "correct_option": 0,
        "explanation": "JavaScript objects can inherit properties and methods through prototypes.",
    },
    {
        "skill": "JavaScript",
        "level": "advanced",
        "question": "What does Object.freeze() do?",
        "options": ["Prevents changes to an object's own properties", "Deletes an object", "Converts an object into an array", "Freezes the browser"],
        "correct_option": 0,
        "explanation": "Object.freeze() prevents extensions and changes to own property descriptors.",
    },
    {
        "skill": "JavaScript",
        "level": "advanced",
        "question": "What is the purpose of WeakMap?",
        "options": ["Store key-value pairs with weakly held object keys", "Store only strings", "Sort object properties", "Create immutable arrays"],
        "correct_option": 0,
        "explanation": "WeakMap keys are weakly held objects, allowing garbage collection when otherwise unreachable.",
    },
    {
        "skill": "JavaScript",
        "level": "advanced",
        "question": "Which queue processes promise callbacks in the event loop?",
        "options": ["Task queue", "Microtask queue", "Render queue only", "Network queue"],
        "correct_option": 1,
        "explanation": "Promise reactions are scheduled as microtasks.",
    },
    {
        "skill": "JavaScript",
        "level": "advanced",
        "question": "What does Function.prototype.bind() return?",
        "options": ["A new function with a bound this value", "The function result immediately", "A promise", "An array of arguments"],
        "correct_option": 0,
        "explanation": "bind() returns a new function with a specified this value and optional preset arguments.",
    },
    {
        "skill": "JavaScript",
        "level": "advanced",
        "question": "What is a generator function declared with?",
        "options": ["async", "function*", "yield()", "generator"],
        "correct_option": 1,
        "explanation": "A generator function uses function* and can yield values.",
    },
    {
        "skill": "JavaScript",
        "level": "advanced",
        "question": "What is the purpose of AbortController?",
        "options": ["Cancel supported asynchronous operations such as fetch requests", "Restart the JavaScript engine", "Delete browser cookies", "Pause all event listeners"],
        "correct_option": 0,
        "explanation": "AbortController can signal cancellation to APIs such as fetch.",
    },
    {
        "skill": "JavaScript",
        "level": "advanced",
        "question": "What does dynamic import() return?",
        "options": ["A Promise for a module namespace object", "A synchronous string", "A CSS stylesheet", "A function constructor"],
        "correct_option": 0,
        "explanation": "Dynamic import() asynchronously loads a module and returns a promise.",
    },



        # CSS - BEGINNER
    {
        "skill": "CSS",
        "level": "beginner",
        "question": "What does CSS stand for?",
        "options": ["Cascading Style Sheets", "Computer Style System", "Creative Styling Syntax", "Colorful Style Sheets"],
        "correct_option": 0,
        "explanation": "CSS stands for Cascading Style Sheets.",
    },
    {
        "skill": "CSS",
        "level": "beginner",
        "question": "Which HTML tag is used to link an external CSS file?",
        "options": ["<style>", "<css>", "<link>", "<script>"],
        "correct_option": 2,
        "explanation": "The link element connects an external stylesheet to an HTML document.",
    },
    {
        "skill": "CSS",
        "level": "beginner",
        "question": "Which property changes the text color?",
        "options": ["background", "font-style", "color", "text-size"],
        "correct_option": 2,
        "explanation": "The color property sets the foreground color of text.",
    },
    {
        "skill": "CSS",
        "level": "beginner",
        "question": "Which property changes the background color?",
        "options": ["background-color", "color", "font-color", "bg"],
        "correct_option": 0,
        "explanation": "background-color sets an element's background color.",
    },
    {
        "skill": "CSS",
        "level": "beginner",
        "question": "Which selector targets an element by its ID?",
        "options": [".", "#", "*", "&"],
        "correct_option": 1,
        "explanation": "The # symbol selects an element by its ID.",
    },
    {
        "skill": "CSS",
        "level": "beginner",
        "question": "Which selector targets elements by their class?",
        "options": ["#", ".", "@", "*"],
        "correct_option": 1,
        "explanation": "The dot selector targets elements with a matching class.",
    },
    {
        "skill": "CSS",
        "level": "beginner",
        "question": "Which property controls the size of text?",
        "options": ["font-weight", "font-size", "text-style", "size"],
        "correct_option": 1,
        "explanation": "font-size controls the size of text.",
    },
    {
        "skill": "CSS",
        "level": "beginner",
        "question": "Which property adds space inside an element's border?",
        "options": ["margin", "padding", "outline", "gap"],
        "correct_option": 1,
        "explanation": "Padding creates space between content and the border.",
    },
    {
        "skill": "CSS",
        "level": "beginner",
        "question": "Which property adds space outside an element's border?",
        "options": ["padding", "margin", "border-spacing", "inset"],
        "correct_option": 1,
        "explanation": "Margin creates space outside an element's border.",
    },
    {
        "skill": "CSS",
        "level": "beginner",
        "question": "Which CSS property makes text bold?",
        "options": ["font-style", "font-weight", "text-decoration", "font-family"],
        "correct_option": 1,
        "explanation": "font-weight controls the thickness of text.",
    },

    # CSS - INTERMEDIATE
    {
        "skill": "CSS",
        "level": "intermediate",
        "question": "Which display value enables a flexible box layout?",
        "options": ["block", "inline", "flex", "static"],
        "correct_option": 2,
        "explanation": "display: flex enables the Flexbox layout model.",
    },
    {
        "skill": "CSS",
        "level": "intermediate",
        "question": "Which property aligns flex items along the main axis?",
        "options": ["align-items", "justify-content", "align-content", "text-align"],
        "correct_option": 1,
        "explanation": "justify-content distributes items along the main axis.",
    },
    {
        "skill": "CSS",
        "level": "intermediate",
        "question": "Which property aligns flex items along the cross axis?",
        "options": ["justify-content", "align-items", "flex-wrap", "order"],
        "correct_option": 1,
        "explanation": "align-items controls alignment along the cross axis.",
    },
    {
        "skill": "CSS",
        "level": "intermediate",
        "question": "Which CSS layout system uses rows and columns?",
        "options": ["Float", "Grid", "Inline", "Position"],
        "correct_option": 1,
        "explanation": "CSS Grid is a two-dimensional layout system.",
    },
    {
        "skill": "CSS",
        "level": "intermediate",
        "question": "Which pseudo-class applies styles when a user points at an element?",
        "options": [":active", ":focus", ":hover", ":visited"],
        "correct_option": 2,
        "explanation": ":hover applies styles while the pointer is over an element.",
    },
    {
        "skill": "CSS",
        "level": "intermediate",
        "question": "What does position: absolute do?",
        "options": ["Positions relative to the nearest positioned ancestor", "Always positions relative to the viewport", "Keeps the element in normal flow", "Centers the element automatically"],
        "correct_option": 0,
        "explanation": "An absolutely positioned element uses its nearest positioned ancestor as its containing block.",
    },
    {
        "skill": "CSS",
        "level": "intermediate",
        "question": "Which property controls stacking order of positioned elements?",
        "options": ["display", "z-index", "opacity", "overflow"],
        "correct_option": 1,
        "explanation": "z-index controls stacking order within stacking contexts.",
    },
    {
        "skill": "CSS",
        "level": "intermediate",
        "question": "Which unit is relative to the root element's font size?",
        "options": ["px", "em", "rem", "%"],
        "correct_option": 2,
        "explanation": "rem is relative to the root element's font size.",
    },
    {
        "skill": "CSS",
        "level": "intermediate",
        "question": "Which rule applies styles based on screen size or device conditions?",
        "options": ["@import", "@media", "@font-face", "@keyframes"],
        "correct_option": 1,
        "explanation": "@media enables responsive styles based on media features.",
    },
    {
        "skill": "CSS",
        "level": "intermediate",
        "question": "Which property controls what happens when content overflows an element?",
        "options": ["visibility", "overflow", "position", "float"],
        "correct_option": 1,
        "explanation": "overflow controls how excess content is handled.",
    },

    # CSS - ADVANCED
    {
        "skill": "CSS",
        "level": "advanced",
        "question": "What determines which CSS declaration wins when specificity is equal?",
        "options": ["The first declaration", "The later declaration in source order", "The shortest selector", "The oldest stylesheet"],
        "correct_option": 1,
        "explanation": "When origin, importance, and specificity are equal, later source order wins.",
    },
    {
        "skill": "CSS",
        "level": "advanced",
        "question": "Which selector has the highest specificity?",
        "options": ["p", ".container", "#header", "*"],
        "correct_option": 2,
        "explanation": "An ID selector has greater specificity than a class or element selector.",
    },
    {
        "skill": "CSS",
        "level": "advanced",
        "question": "What does box-sizing: border-box do?",
        "options": ["Includes padding and border within the declared width and height", "Removes all padding", "Makes an element circular", "Adds margin to the content"],
        "correct_option": 0,
        "explanation": "border-box includes content, padding, and border in the specified dimensions.",
    },
    {
        "skill": "CSS",
        "level": "advanced",
        "question": "Which CSS feature defines reusable custom properties?",
        "options": ["CSS variables", "Pseudo-elements", "Media queries", "Transforms"],
        "correct_option": 0,
        "explanation": "Custom properties are declared using names beginning with -- and accessed with var().",
    },
    {
        "skill": "CSS",
        "level": "advanced",
        "question": "Which at-rule defines animation keyframes?",
        "options": ["@media", "@supports", "@keyframes", "@layer"],
        "correct_option": 2,
        "explanation": "@keyframes defines the stages of a CSS animation.",
    },
    {
        "skill": "CSS",
        "level": "advanced",
        "question": "What does the transform property allow?",
        "options": ["Move, rotate, scale, or skew elements", "Change database records", "Load external fonts only", "Control HTML form submission"],
        "correct_option": 0,
        "explanation": "transform applies geometric transformations to elements.",
    },
    {
        "skill": "CSS",
        "level": "advanced",
        "question": "What is the purpose of will-change?",
        "options": ["Hint that an element may change a property", "Force every element to repaint", "Disable animations", "Change the CSS cascade"],
        "correct_option": 0,
        "explanation": "will-change hints to the browser about upcoming changes so it may optimize rendering.",
    },
    {
        "skill": "CSS",
        "level": "advanced",
        "question": "What does the clamp() function do?",
        "options": ["Sets a value between a minimum and maximum", "Removes an element", "Creates a grid", "Defines an animation"],
        "correct_option": 0,
        "explanation": "clamp() constrains a value between specified minimum and maximum limits.",
    },
    {
        "skill": "CSS",
        "level": "advanced",
        "question": "Which property controls whether an element creates a new stacking context in some cases?",
        "options": ["opacity", "font-family", "letter-spacing", "text-align"],
        "correct_option": 0,
        "explanation": "An opacity value below 1 creates a stacking context.",
    },
    {
        "skill": "CSS",
        "level": "advanced",
        "question": "What is the purpose of CSS containment?",
        "options": ["Limit layout, style, or paint effects within an element", "Prevent all JavaScript execution", "Encrypt stylesheets", "Remove the DOM tree"],
        "correct_option": 0,
        "explanation": "CSS containment can isolate parts of the page and improve rendering performance.",
    },



        # HTML - BEGINNER
    {
        "skill": "HTML",
        "level": "beginner",
        "question": "What does HTML stand for?",
        "options": ["HyperText Markup Language", "HighText Machine Language", "HyperTransfer Main Language", "Home Tool Markup Language"],
        "correct_option": 0,
        "explanation": "HTML stands for HyperText Markup Language.",
    },
    {
        "skill": "HTML",
        "level": "beginner",
        "question": "Which tag defines the largest standard heading?",
        "options": ["<heading>", "<h6>", "<h1>", "<head>"],
        "correct_option": 2,
        "explanation": "The h1 element represents the highest-level heading.",
    },
    {
        "skill": "HTML",
        "level": "beginner",
        "question": "Which tag creates a hyperlink?",
        "options": ["<link>", "<a>", "<href>", "<url>"],
        "correct_option": 1,
        "explanation": "The a element creates hyperlinks.",
    },
    {
        "skill": "HTML",
        "level": "beginner",
        "question": "Which tag displays an image?",
        "options": ["<image>", "<picture-src>", "<img>", "<photo>"],
        "correct_option": 2,
        "explanation": "The img element embeds an image.",
    },
    {
        "skill": "HTML",
        "level": "beginner",
        "question": "Which attribute specifies an image's source?",
        "options": ["href", "src", "alt", "link"],
        "correct_option": 1,
        "explanation": "The src attribute specifies the image resource URL.",
    },
    {
        "skill": "HTML",
        "level": "beginner",
        "question": "Which tag creates an unordered list?",
        "options": ["<ol>", "<ul>", "<li>", "<list>"],
        "correct_option": 1,
        "explanation": "The ul element creates an unordered list.",
    },
    {
        "skill": "HTML",
        "level": "beginner",
        "question": "Which tag creates a paragraph?",
        "options": ["<para>", "<text>", "<p>", "<paragraph>"],
        "correct_option": 2,
        "explanation": "The p element represents a paragraph.",
    },
    {
        "skill": "HTML",
        "level": "beginner",
        "question": "Which attribute provides alternative text for an image?",
        "options": ["title", "src", "alt", "description"],
        "correct_option": 2,
        "explanation": "The alt attribute provides alternative text for an image.",
    },
    {
        "skill": "HTML",
        "level": "beginner",
        "question": "Which tag creates a form?",
        "options": ["<input>", "<form>", "<fieldset>", "<submit>"],
        "correct_option": 1,
        "explanation": "The form element groups controls for submitting user input.",
    },
    {
        "skill": "HTML",
        "level": "beginner",
        "question": "Which declaration identifies an HTML5 document?",
        "options": ["<html5>", "<!DOCTYPE html>", "<doctype5>", "<?html>"],
        "correct_option": 1,
        "explanation": "The DOCTYPE declaration identifies the document as HTML.",
    },

    # HTML - INTERMEDIATE
    {
        "skill": "HTML",
        "level": "intermediate",
        "question": "Which semantic element represents the main content of a document?",
        "options": ["<section>", "<main>", "<aside>", "<footer>"],
        "correct_option": 1,
        "explanation": "The main element represents the dominant content of the document.",
    },
    {
        "skill": "HTML",
        "level": "intermediate",
        "question": "Which element is used to group introductory content?",
        "options": ["<header>", "<article>", "<nav>", "<summary>"],
        "correct_option": 0,
        "explanation": "The header element represents introductory content or navigational aids.",
    },
    {
        "skill": "HTML",
        "level": "intermediate",
        "question": "Which attribute makes a form field mandatory?",
        "options": ["mandatory", "required", "validate", "must"],
        "correct_option": 1,
        "explanation": "The required attribute prevents form submission when the field is empty.",
    },
    {
        "skill": "HTML",
        "level": "intermediate",
        "question": "Which input type is designed for email addresses?",
        "options": ["type='text'", "type='email'", "type='mail'", "type='address'"],
        "correct_option": 1,
        "explanation": "The email input type provides built-in email-format validation.",
    },
    {
        "skill": "HTML",
        "level": "intermediate",
        "question": "Which element is used to embed video?",
        "options": ["<media>", "<movie>", "<video>", "<source>"],
        "correct_option": 2,
        "explanation": "The video element embeds video content.",
    },
    {
        "skill": "HTML",
        "level": "intermediate",
        "question": "Which element defines a table row?",
        "options": ["<td>", "<th>", "<tr>", "<table-row>"],
        "correct_option": 2,
        "explanation": "The tr element defines a row in an HTML table.",
    },
    {
        "skill": "HTML",
        "level": "intermediate",
        "question": "Which attribute associates a label with a form control?",
        "options": ["for", "name", "value", "target"],
        "correct_option": 0,
        "explanation": "The label's for attribute matches the control's id.",
    },
    {
        "skill": "HTML",
        "level": "intermediate",
        "question": "Which tag is used to define navigation links?",
        "options": ["<navigate>", "<nav>", "<menu-link>", "<links>"],
        "correct_option": 1,
        "explanation": "The nav element represents a section containing navigation links.",
    },
    {
        "skill": "HTML",
        "level": "intermediate",
        "question": "What does the target='_blank' attribute do on a link?",
        "options": ["Opens the link in a new browsing context", "Downloads the link", "Removes the hyperlink", "Opens the link in the same frame"],
        "correct_option": 0,
        "explanation": "target='_blank' opens a link in a new tab or window, depending on the browser.",
    },
    {
        "skill": "HTML",
        "level": "intermediate",
        "question": "Which element provides a caption for a figure?",
        "options": ["<caption>", "<figcaption>", "<legend>", "<label>"],
        "correct_option": 1,
        "explanation": "figcaption provides a caption for its parent figure element.",
    },

    # HTML - ADVANCED
    {
        "skill": "HTML",
        "level": "advanced",
        "question": "What is the purpose of the ARIA attributes?",
        "options": ["Improve accessibility by exposing semantics and states", "Apply CSS animations", "Execute JavaScript", "Create database connections"],
        "correct_option": 0,
        "explanation": "ARIA attributes communicate roles, states, and properties to assistive technologies.",
    },
    {
        "skill": "HTML",
        "level": "advanced",
        "question": "What does the defer attribute do on an external script?",
        "options": ["Executes the script before parsing HTML", "Downloads the script and executes it after HTML parsing", "Prevents the script from loading", "Runs the script repeatedly"],
        "correct_option": 1,
        "explanation": "Deferred scripts execute after document parsing and before DOMContentLoaded.",
    },
    {
        "skill": "HTML",
        "level": "advanced",
        "question": "What is the purpose of the srcset attribute on an image?",
        "options": ["Provide multiple image sources for different display conditions", "Set an image border", "Add alternative text", "Control image animation"],
        "correct_option": 0,
        "explanation": "srcset allows the browser to choose an appropriate image resource.",
    },
    {
        "skill": "HTML",
        "level": "advanced",
        "question": "Which element associates additional details with a disclosure widget?",
        "options": ["<details>", "<dialog>", "<summary>", "<aside>"],
        "correct_option": 2,
        "explanation": "The summary element provides the visible label for a details disclosure widget.",
    },
    {
        "skill": "HTML",
        "level": "advanced",
        "question": "What is the purpose of the sandbox attribute on an iframe?",
        "options": ["Restrict capabilities of embedded content", "Increase iframe width", "Enable browser downloads automatically", "Apply responsive CSS"],
        "correct_option": 0,
        "explanation": "sandbox applies restrictions to content inside an iframe.",
    },
    {
        "skill": "HTML",
        "level": "advanced",
        "question": "Which attribute specifies that a form should use a particular HTTP method?",
        "options": ["method", "action", "enctype", "target"],
        "correct_option": 0,
        "explanation": "The method attribute specifies how form data is submitted, such as GET or POST.",
    },
    {
        "skill": "HTML",
        "level": "advanced",
        "question": "What does the content attribute of a meta element provide?",
        "options": ["The value associated with the meta element's name or property", "A stylesheet URL", "A JavaScript function", "The page's body content"],
        "correct_option": 0,
        "explanation": "The content attribute provides metadata corresponding to the name or property attribute.",
    },
    {
        "skill": "HTML",
        "level": "advanced",
        "question": "Which element represents self-contained content that could be independently distributed?",
        "options": ["<article>", "<span>", "<b>", "<br>"],
        "correct_option": 0,
        "explanation": "The article element represents self-contained, independently distributable content.",
    },
    {
        "skill": "HTML",
        "level": "advanced",
        "question": "What is the purpose of the picture element?",
        "options": ["Provide alternative image sources for different conditions", "Create image galleries automatically", "Apply image filters", "Convert images into SVG"],
        "correct_option": 0,
        "explanation": "The picture element provides multiple image sources for responsive or art-directed images.",
    },
    {
        "skill": "HTML",
        "level": "advanced",
        "question": "Which attribute can help prevent a form control from being submitted?",
        "options": ["disabled", "required", "autofocus", "placeholder"],
        "correct_option": 0,
        "explanation": "Disabled form controls are not submitted with the form.",
    },



    # ==========================================
    # PYTHON - ADDITIONAL 5 EASY QUESTIONS
    # ==========================================

    {
        "skill": "Python",
        "level": "beginner",
        "question": "Which keyword is used to define an anonymous function in Python?",
        "options": ["def", "lambda", "func", "return"],
        "correct_option": 1,
        "explanation": "The lambda keyword creates small anonymous functions."
    },
    {
        "skill": "Python",
        "level": "beginner",
        "question": "What does the len() function return?",
        "options": ["The data type", "The memory address", "The number of items", "The last item"],
        "correct_option": 2,
        "explanation": "len() returns the number of items in an object."
    },
    {
        "skill": "Python",
        "level": "beginner",
        "question": "Which operator is used for exponentiation in Python?",
        "options": ["^", "**", "//", "%%"],
        "correct_option": 1,
        "explanation": "The ** operator performs exponentiation."
    },
    {
        "skill": "Python",
        "level": "beginner",
        "question": "Which method removes whitespace from both ends of a string?",
        "options": ["strip()", "split()", "replace()", "join()"],
        "correct_option": 0,
        "explanation": "The strip() method removes leading and trailing whitespace."
    },
    {
        "skill": "Python",
        "level": "beginner",
        "question": "What is the result of bool([])?",
        "options": ["True", "False", "None", "Error"],
        "correct_option": 1,
        "explanation": "An empty list is considered falsy in Python."
    },

    # ==========================================
    # PYTHON - ADDITIONAL 5 MEDIUM QUESTIONS
    # ==========================================

    {
        "skill": "Python",
        "level": "intermediate",
        "question": "What is the main purpose of the __init__ method in a Python class?",
        "options": ["Destroy an object", "Initialize an object's attributes", "Import a module", "Define a class variable"],
        "correct_option": 1,
        "explanation": "__init__ initializes an instance when an object is created."
    },
    {
        "skill": "Python",
        "level": "intermediate",
        "question": "Which statement correctly creates a shallow copy of a list?",
        "options": ["list.copy()", "list.clear()", "list.reverse()", "list.extend()"],
        "correct_option": 0,
        "explanation": "The copy() method creates a shallow copy of a list."
    },
    {
        "skill": "Python",
        "level": "intermediate",
        "question": "What does the enumerate() function provide when iterating over a sequence?",
        "options": ["Only values", "Only indexes", "Index-value pairs", "Sorted values"],
        "correct_option": 2,
        "explanation": "enumerate() produces pairs containing an index and its corresponding value."
    },
    {
        "skill": "Python",
        "level": "intermediate",
        "question": "Which exception is raised when accessing a dictionary key that does not exist using square brackets?",
        "options": ["IndexError", "KeyError", "ValueError", "AttributeError"],
        "correct_option": 1,
        "explanation": "Accessing a missing dictionary key with square brackets raises KeyError."
    },
    {
        "skill": "Python",
        "level": "intermediate",
        "question": "What is the purpose of the finally block in exception handling?",
        "options": ["Handle only syntax errors", "Run code only when an exception occurs", "Run cleanup code regardless of whether an exception occurs", "Stop all exceptions"],
        "correct_option": 2,
        "explanation": "The finally block normally executes whether an exception occurs or not."
    },

    # ==========================================
    # PYTHON - ADDITIONAL 5 HARD QUESTIONS
    # ==========================================

    {
        "skill": "Python",
        "level": "advanced",
        "question": "What is the Global Interpreter Lock (GIL) in traditional CPython builds?",
        "options": ["A lock that prevents all file operations", "A mechanism that allows only one thread to execute Python bytecode at a time", "A tool for managing database connections", "A feature that disables multiprocessing"],
        "correct_option": 1,
        "explanation": "The GIL traditionally restricts execution of Python bytecode to one thread at a time within a process."
    },
    {
        "skill": "Python",
        "level": "advanced",
        "question": "Which special method is commonly used to define the behavior of the + operator for custom objects?",
        "options": ["__add__", "__plus__", "__sum__", "__concat__"],
        "correct_option": 0,
        "explanation": "__add__ implements addition behavior for custom objects."
    },
    {
        "skill": "Python",
        "level": "advanced",
        "question": "What does functools.wraps help preserve when writing a decorator?",
        "options": ["The original function's metadata", "The function's local variables", "The function's execution speed", "The function's return type at runtime"],
        "correct_option": 0,
        "explanation": "functools.wraps preserves metadata such as the original function's name and docstring."
    },
    {
        "skill": "Python",
        "level": "advanced",
        "question": "What is the primary purpose of a metaclass in Python?",
        "options": ["Create module-level variables", "Control how classes are created", "Automatically execute every class method", "Replace inheritance"],
        "correct_option": 1,
        "explanation": "A metaclass customizes the process of class creation."
    },
    {
        "skill": "Python",
        "level": "advanced",
        "question": "What does the nonlocal keyword allow a nested function to do?",
        "options": ["Modify a variable in an enclosing function scope", "Modify a global module directly", "Create a new class", "Import a local module"],
        "correct_option": 0,
        "explanation": "nonlocal allows assignment to a variable in the nearest enclosing function scope."
    },




    # ==========================================
    # JAVA - ADDITIONAL 5 EASY QUESTIONS
    # ==========================================

    {
        "skill": "Java",
        "level": "beginner",
        "question": "Which keyword is used to create an object in Java?",
        "options": ["class", "new", "this", "static"],
        "correct_option": 1,
        "explanation": "The new keyword creates an object and allocates memory for it."
    },
    {
        "skill": "Java",
        "level": "beginner",
        "question": "Which method is the entry point of a standard Java application?",
        "options": ["start()", "run()", "main()", "execute()"],
        "correct_option": 2,
        "explanation": "The main method is the conventional entry point of a Java application."
    },
    {
        "skill": "Java",
        "level": "beginner",
        "question": "Which data type stores a single 16-bit Unicode character in Java?",
        "options": ["String", "char", "boolean", "byte"],
        "correct_option": 1,
        "explanation": "The char primitive type represents a 16-bit Unicode code unit."
    },
    {
        "skill": "Java",
        "level": "beginner",
        "question": "Which symbol terminates most Java statements?",
        "options": [".", ":", ";", ","],
        "correct_option": 2,
        "explanation": "Most Java statements end with a semicolon."
    },
    {
        "skill": "Java",
        "level": "beginner",
        "question": "Which keyword is used to inherit a class in Java?",
        "options": ["implements", "extends", "inherits", "super"],
        "correct_option": 1,
        "explanation": "The extends keyword establishes class inheritance."
    },

    # ==========================================
    # JAVA - ADDITIONAL 5 MEDIUM QUESTIONS
    # ==========================================

    {
        "skill": "Java",
        "level": "intermediate",
        "question": "What is method overloading in Java?",
        "options": ["Defining methods with the same name but different parameter lists", "Replacing a parent method in a subclass", "Calling a method recursively", "Defining multiple classes with the same name"],
        "correct_option": 0,
        "explanation": "Method overloading allows methods to share a name while having different parameter lists."
    },
    {
        "skill": "Java",
        "level": "intermediate",
        "question": "Which collection does not allow duplicate elements?",
        "options": ["ArrayList", "LinkedList", "HashSet", "Vector"],
        "correct_option": 2,
        "explanation": "HashSet stores unique elements and does not allow duplicates."
    },
    {
        "skill": "Java",
        "level": "intermediate",
        "question": "What is the purpose of the final keyword when applied to a variable?",
        "options": ["It makes the variable private", "It prevents reassignment after initialization", "It deletes the variable", "It makes the variable static"],
        "correct_option": 1,
        "explanation": "A final variable can be assigned only once."
    },
    {
        "skill": "Java",
        "level": "intermediate",
        "question": "Which interface is commonly used to define a task that returns a result from an ExecutorService?",
        "options": ["Runnable", "Callable", "Serializable", "Comparable"],
        "correct_option": 1,
        "explanation": "Callable can return a result and throw checked exceptions."
    },
    {
        "skill": "Java",
        "level": "intermediate",
        "question": "What does the @Override annotation indicate?",
        "options": ["A method overloads another method", "A method overrides an inherited method", "A class cannot be extended", "A method is private"],
        "correct_option": 1,
        "explanation": "@Override tells the compiler that the method is intended to override an inherited method."
    },

    # ==========================================
    # JAVA - ADDITIONAL 5 HARD QUESTIONS
    # ==========================================

    {
        "skill": "Java",
        "level": "advanced",
        "question": "What does the volatile keyword guarantee for a shared variable?",
        "options": ["Atomicity of all compound operations", "Visibility of writes across threads under the Java Memory Model", "Automatic synchronization of every method", "Permanent storage of the variable"],
        "correct_option": 1,
        "explanation": "Volatile provides visibility and ordering guarantees, but does not make compound operations atomic."
    },
    {
        "skill": "Java",
        "level": "advanced",
        "question": "Which JVM memory area stores per-thread Java method call frames?",
        "options": ["Heap", "Method area", "Java virtual machine stack", "Code cache"],
        "correct_option": 2,
        "explanation": "Each thread has its own JVM stack containing frames for method invocations."
    },
    {
        "skill": "Java",
        "level": "advanced",
        "question": "What is type erasure in Java generics?",
        "options": ["Removing all class definitions", "Replacing generic type parameters with bounds or Object during compilation", "Deleting objects from the heap", "Converting interfaces into abstract classes"],
        "correct_option": 1,
        "explanation": "Java implements generics through type erasure, removing most generic type information at runtime."
    },
    {
        "skill": "Java",
        "level": "advanced",
        "question": "What is the main purpose of the CompletableFuture class?",
        "options": ["Manage database schemas", "Support asynchronous computation and composition", "Replace all Java collections", "Create operating system processes"],
        "correct_option": 1,
        "explanation": "CompletableFuture supports asynchronous tasks and chaining dependent computations."
    },
    {
        "skill": "Java",
        "level": "advanced",
        "question": "What does the happens-before relationship establish in the Java Memory Model?",
        "options": ["A guaranteed ordering and visibility relationship between actions", "The order of source files during compilation", "The order in which objects are garbage collected", "The order in which classes are imported"],
        "correct_option": 0,
        "explanation": "Happens-before defines when one action's effects must be visible to another action."
    },


    # ==========================================
    # SQL - ADDITIONAL 5 EASY QUESTIONS
    # ==========================================

    {
        "skill": "SQL",
        "level": "beginner",
        "question": "Which SQL keyword is used to remove duplicate rows from a query result?",
        "options": ["UNIQUE", "DISTINCT", "FILTER", "GROUP"],
        "correct_option": 1,
        "explanation": "DISTINCT removes duplicate rows from the result set."
    },
    {
        "skill": "SQL",
        "level": "beginner",
        "question": "Which SQL operator checks whether a value falls within a specified range?",
        "options": ["LIKE", "IN", "BETWEEN", "EXISTS"],
        "correct_option": 2,
        "explanation": "BETWEEN checks whether a value falls within an inclusive range."
    },
    {
        "skill": "SQL",
        "level": "beginner",
        "question": "Which SQL function returns the largest value in a column?",
        "options": ["MIN()", "COUNT()", "MAX()", "SUM()"],
        "correct_option": 2,
        "explanation": "MAX() returns the largest value in the selected column."
    },
    {
        "skill": "SQL",
        "level": "beginner",
        "question": "Which clause is used to sort query results in ascending or descending order?",
        "options": ["GROUP BY", "ORDER BY", "SORT", "HAVING"],
        "correct_option": 1,
        "explanation": "ORDER BY sorts query results using ASC or DESC."
    },
    {
        "skill": "SQL",
        "level": "beginner",
        "question": "Which constraint ensures that a column cannot contain NULL values?",
        "options": ["UNIQUE", "DEFAULT", "NOT NULL", "CHECK"],
        "correct_option": 2,
        "explanation": "The NOT NULL constraint prevents NULL values in a column."
    },

    # ==========================================
    # SQL - ADDITIONAL 5 MEDIUM QUESTIONS
    # ==========================================

    {
        "skill": "SQL",
        "level": "intermediate",
        "question": "Which JOIN returns all rows from the left table and matching rows from the right table?",
        "options": ["INNER JOIN", "LEFT JOIN", "CROSS JOIN", "SELF JOIN"],
        "correct_option": 1,
        "explanation": "LEFT JOIN retains every row from the left table, using NULLs for unmatched right-side columns."
    },
    {
        "skill": "SQL",
        "level": "intermediate",
        "question": "Which clause filters grouped records based on an aggregate condition?",
        "options": ["WHERE", "ORDER BY", "HAVING", "DISTINCT"],
        "correct_option": 2,
        "explanation": "HAVING filters groups after GROUP BY, often using aggregate functions."
    },
    {
        "skill": "SQL",
        "level": "intermediate",
        "question": "What does COUNT(column_name) count?",
        "options": ["All rows including NULL values", "Only non-NULL values in the column", "Only distinct values", "Only numeric values"],
        "correct_option": 1,
        "explanation": "COUNT(column_name) ignores NULL values; COUNT(*) counts rows."
    },
    {
        "skill": "SQL",
        "level": "intermediate",
        "question": "What is a foreign key primarily used for?",
        "options": ["To uniquely identify every row in its own table", "To establish a relationship and enforce referential integrity between tables", "To automatically sort records", "To encrypt a column"],
        "correct_option": 1,
        "explanation": "A foreign key references a candidate key, commonly a primary key, in another or the same table."
    },
    {
        "skill": "SQL",
        "level": "intermediate",
        "question": "Which SQL expression safely replaces a NULL value with a specified alternative in MySQL?",
        "options": ["IFNULL()", "IS NULL", "NULLIF()", "CHECKNULL()"],
        "correct_option": 0,
        "explanation": "MySQL IFNULL(expr1, expr2) returns expr2 when expr1 is NULL."
    },

    # ==========================================
    # SQL - ADDITIONAL 5 HARD QUESTIONS
    # ==========================================

    {
        "skill": "SQL",
        "level": "advanced",
        "question": "What is the main purpose of a database index?",
        "options": ["To eliminate the need for primary keys", "To speed up data retrieval for suitable queries", "To prevent all duplicate records", "To automatically normalize tables"],
        "correct_option": 1,
        "explanation": "Indexes can improve lookup and sorting performance, with additional storage and write costs."
    },
    {
        "skill": "SQL",
        "level": "advanced",
        "question": "Which ACID property ensures that a transaction is treated as an indivisible unit?",
        "options": ["Consistency", "Isolation", "Durability", "Atomicity"],
        "correct_option": 3,
        "explanation": "Atomicity means all operations in a transaction succeed together or are rolled back."
    },
    {
        "skill": "SQL",
        "level": "advanced",
        "question": "What is a correlated subquery?",
        "options": ["A subquery that runs independently of the outer query", "A subquery that references columns from the outer query", "A query that always returns one row", "A query that creates a temporary table"],
        "correct_option": 1,
        "explanation": "A correlated subquery depends on values from its outer query."
    },
    {
        "skill": "SQL",
        "level": "advanced",
        "question": "What is the main benefit of using a window function?",
        "options": ["It removes all duplicate rows", "It performs calculations across related rows without collapsing them into one row per group", "It permanently stores query results", "It replaces every JOIN"],
        "correct_option": 1,
        "explanation": "Window functions calculate across a related set of rows while retaining individual result rows."
    },
    {
        "skill": "SQL",
        "level": "advanced",
        "question": "What does the database query optimizer primarily determine?",
        "options": ["The best execution strategy for a query", "The database user's password", "The table's display format", "The order in which columns were created"],
        "correct_option": 0,
        "explanation": "The query optimizer evaluates possible execution plans and chooses an efficient plan."
    },




    # ==========================================
    # DJANGO - ADDITIONAL 5 EASY QUESTIONS
    # ==========================================

    {
        "skill": "Django",
        "level": "beginner",
        "question": "Which command starts Django's development server?",
        "options": ["python manage.py runserver", "python manage.py startapp", "python manage.py migrate", "python manage.py collectstatic"],
        "correct_option": 0,
        "explanation": "The runserver command starts Django's built-in development server."
    },
    {
        "skill": "Django",
        "level": "beginner",
        "question": "Which file commonly defines URL patterns in a Django application?",
        "options": ["models.py", "urls.py", "admin.py", "apps.py"],
        "correct_option": 1,
        "explanation": "The urls.py file maps URL patterns to views."
    },
    {
        "skill": "Django",
        "level": "beginner",
        "question": "Which Django component handles a request and returns a response?",
        "options": ["Model", "Migration", "View", "Template tag"],
        "correct_option": 2,
        "explanation": "A view processes a request and returns an HTTP response."
    },
    {
        "skill": "Django",
        "level": "beginner",
        "question": "Which command creates migration files from model changes?",
        "options": ["makemigrations", "migrate", "createsuperuser", "check"],
        "correct_option": 0,
        "explanation": "makemigrations generates migration files based on model changes."
    },
    {
        "skill": "Django",
        "level": "beginner",
        "question": "Which Django file is commonly used to register models for the admin site?",
        "options": ["views.py", "urls.py", "admin.py", "settings.py"],
        "correct_option": 2,
        "explanation": "Models are registered with the Django admin site in admin.py."
    },

    # ==========================================
    # DJANGO - ADDITIONAL 5 MEDIUM QUESTIONS
    # ==========================================

    {
        "skill": "Django",
        "level": "intermediate",
        "question": "What does Django's select_related() method optimize?",
        "options": ["Many-to-many relationships using separate queries", "Foreign key and one-to-one related object retrieval using SQL JOINs", "Static file collection", "Template rendering"],
        "correct_option": 1,
        "explanation": "select_related() uses SQL JOINs to retrieve single-valued related objects efficiently."
    },
    {
        "skill": "Django",
        "level": "intermediate",
        "question": "What is the purpose of prefetch_related()?",
        "options": ["Retrieve related objects using separate queries and combine them in Python", "Create database indexes automatically", "Validate form fields", "Cache every HTTP response"],
        "correct_option": 0,
        "explanation": "prefetch_related() reduces repeated database queries for multi-valued relationships."
    },
    {
        "skill": "Django",
        "level": "intermediate",
        "question": "Which Django feature protects POST requests against cross-site request forgery?",
        "options": ["Django signals", "CSRF middleware and tokens", "URL namespaces", "Database migrations"],
        "correct_option": 1,
        "explanation": "Django uses CSRF protection middleware and tokens to validate unsafe requests."
    },
    {
        "skill": "Django",
        "level": "intermediate",
        "question": "What does get_object_or_404() do?",
        "options": ["Creates a new model object", "Returns an object or raises Http404 if it does not exist", "Deletes an object permanently", "Redirects to the admin page"],
        "correct_option": 1,
        "explanation": "It retrieves an object and raises Http404 when no matching object exists."
    },
    {
        "skill": "Django",
        "level": "intermediate",
        "question": "What is the purpose of Django model migrations?",
        "options": ["Manage changes to the database schema over time", "Compress uploaded files", "Generate HTML templates", "Manage user login sessions only"],
        "correct_option": 0,
        "explanation": "Migrations record and apply database schema changes as models evolve."
    },

    # ==========================================
    # DJANGO - ADDITIONAL 5 HARD QUESTIONS
    # ==========================================

    {
        "skill": "Django",
        "level": "advanced",
        "question": "What does transaction.atomic() guarantee for a block of database operations?",
        "options": ["Every query runs in a separate transaction", "The operations are committed together or rolled back together when an error occurs", "All database reads are cached", "Database constraints are disabled"],
        "correct_option": 1,
        "explanation": "transaction.atomic() provides an atomic transaction boundary."
    },
    {
        "skill": "Django",
        "level": "advanced",
        "question": "What is the purpose of the on_commit() transaction hook?",
        "options": ["Run a callback only after the surrounding transaction successfully commits", "Execute SQL before a transaction starts", "Automatically roll back every transaction", "Disable database autocommit"],
        "correct_option": 0,
        "explanation": "on_commit() schedules a callback to run after a successful commit."
    },
    {
        "skill": "Django",
        "level": "advanced",
        "question": "What does QuerySet.select_for_update() generally do on supported databases?",
        "options": ["Deletes selected rows", "Locks selected rows until the transaction ends", "Creates a permanent table lock", "Caches the selected rows"],
        "correct_option": 1,
        "explanation": "select_for_update() requests row-level locks within a transaction on supported databases."
    },
    {
        "skill": "Django",
        "level": "advanced",
        "question": "What is the primary purpose of a custom Django model manager?",
        "options": ["Define reusable database query operations", "Configure CSS styles", "Register URL routes", "Manage template inheritance"],
        "correct_option": 0,
        "explanation": "Custom managers encapsulate reusable query logic for a model."
    },
    {
        "skill": "Django",
        "level": "advanced",
        "question": "What is the purpose of Django's deconstructible class utility?",
        "options": ["Allow certain Python objects to be serialized into migration files", "Delete old migrations automatically", "Convert models into HTML", "Disable model validation"],
        "correct_option": 0,
        "explanation": "Deconstructible objects can describe their construction so Django can serialize them in migrations."
    },



    # ==========================================
    # JAVASCRIPT - ADDITIONAL 5 EASY QUESTIONS
    # ==========================================

    {
        "skill": "JavaScript",
        "level": "beginner",
        "question": "Which keyword declares a block-scoped variable that cannot be reassigned?",
        "options": ["var", "let", "const", "static"],
        "correct_option": 2,
        "explanation": "const declares a block-scoped binding that cannot be reassigned."
    },
    {
        "skill": "JavaScript",
        "level": "beginner",
        "question": "Which operator checks both value and type equality?",
        "options": ["==", "===", "=", "!="],
        "correct_option": 1,
        "explanation": "The strict equality operator compares values without type coercion."
    },
    {
        "skill": "JavaScript",
        "level": "beginner",
        "question": "Which method adds an element to the end of an array?",
        "options": ["pop()", "shift()", "push()", "unshift()"],
        "correct_option": 2,
        "explanation": "push() appends one or more elements to the end of an array."
    },
    {
        "skill": "JavaScript",
        "level": "beginner",
        "question": "Which function converts a JSON string into a JavaScript value?",
        "options": ["JSON.stringify()", "JSON.parse()", "JSON.convert()", "JSON.decode()"],
        "correct_option": 1,
        "explanation": "JSON.parse() parses a JSON string into a JavaScript value."
    },
    {
        "skill": "JavaScript",
        "level": "beginner",
        "question": "What does the typeof operator return for the value 42?",
        "options": ["integer", "float", "number", "numeric"],
        "correct_option": 2,
        "explanation": "JavaScript reports both integer-like and floating-point numbers as type number."
    },

    # ==========================================
    # JAVASCRIPT - ADDITIONAL 5 MEDIUM QUESTIONS
    # ==========================================

    {
        "skill": "JavaScript",
        "level": "intermediate",
        "question": "What does Array.prototype.map() return?",
        "options": ["The original array after sorting", "A new array containing transformed elements", "A single accumulated value", "The first matching element"],
        "correct_option": 1,
        "explanation": "map() creates a new array from the results of calling a callback on each element."
    },
    {
        "skill": "JavaScript",
        "level": "intermediate",
        "question": "What is a closure in JavaScript?",
        "options": ["A function bundled with access to its lexical environment", "A method that closes browser tabs", "A function that cannot return values", "An object without properties"],
        "correct_option": 0,
        "explanation": "A closure retains access to variables from its surrounding lexical scope."
    },
    {
        "skill": "JavaScript",
        "level": "intermediate",
        "question": "Which method converts a JavaScript object into a JSON string?",
        "options": ["JSON.parse()", "JSON.stringify()", "Object.entries()", "String.toJSON()"],
        "correct_option": 1,
        "explanation": "JSON.stringify() serializes a JavaScript value into a JSON string."
    },
    {
        "skill": "JavaScript",
        "level": "intermediate",
        "question": "What does Promise.all() do when one of its input promises rejects?",
        "options": ["Waits for every promise and always resolves", "Rejects as soon as an input promise rejects", "Ignores the rejected promise", "Automatically retries every promise"],
        "correct_option": 1,
        "explanation": "Promise.all() rejects when any input promise rejects."
    },
    {
        "skill": "JavaScript",
        "level": "intermediate",
        "question": "Which array method returns the first element that satisfies a given condition?",
        "options": ["filter()", "map()", "find()", "reduce()"],
        "correct_option": 2,
        "explanation": "find() returns the first matching element, or undefined if none matches."
    },

    # ==========================================
    # JAVASCRIPT - ADDITIONAL 5 HARD QUESTIONS
    # ==========================================

    {
        "skill": "JavaScript",
        "level": "advanced",
        "question": "What is the event loop primarily responsible for?",
        "options": ["Compiling JavaScript into machine code", "Coordinating the execution of queued callbacks and asynchronous tasks", "Creating HTML elements automatically", "Managing database transactions"],
        "correct_option": 1,
        "explanation": "The event loop coordinates task queues and execution in JavaScript runtimes."
    },
    {
        "skill": "JavaScript",
        "level": "advanced",
        "question": "What is the key difference between a microtask and a typical timer task?",
        "options": ["Microtasks are generally processed after the current stack empties and before the next task", "Microtasks always run in a separate operating system thread", "Timer tasks always run before microtasks", "Microtasks cannot execute callbacks"],
        "correct_option": 0,
        "explanation": "The microtask queue is generally drained before the event loop proceeds to the next task."
    },
    {
        "skill": "JavaScript",
        "level": "advanced",
        "question": "What does Object.freeze() do to an object?",
        "options": ["Deletes all properties", "Prevents extensions and makes existing own data properties non-writable and non-configurable", "Deeply freezes every nested object", "Converts the object into a string"],
        "correct_option": 1,
        "explanation": "Object.freeze() is shallow; nested objects are not automatically frozen."
    },
    {
        "skill": "JavaScript",
        "level": "advanced",
        "question": "What is the purpose of the Symbol type in JavaScript?",
        "options": ["Represent unique primitive values", "Store only numeric values", "Create asynchronous functions", "Replace all object keys"],
        "correct_option": 0,
        "explanation": "Each Symbol() call creates a unique primitive value often used as an object property key."
    },
    {
        "skill": "JavaScript",
        "level": "advanced",
        "question": "What does the AbortController API allow developers to do?",
        "options": ["Cancel supported asynchronous operations such as fetch requests", "Restart the JavaScript engine", "Delete browser cookies automatically", "Pause all event listeners"],
        "correct_option": 0,
        "explanation": "AbortController provides an AbortSignal that can cancel supported operations."
    },



    # ==========================================
    # CSS - ADDITIONAL 5 EASY QUESTIONS
    # ==========================================

    {
        "skill": "CSS",
        "level": "beginner",
        "question": "Which CSS property changes the text color of an element?",
        "options": ["background", "font-style", "color", "text-align"],
        "correct_option": 2,
        "explanation": "The color property sets the foreground color of text."
    },
    {
        "skill": "CSS",
        "level": "beginner",
        "question": "Which CSS selector targets an element with the id value 'header'?",
        "options": [".header", "#header", "*header", "header#"],
        "correct_option": 1,
        "explanation": "The # selector targets an element by its ID."
    },
    {
        "skill": "CSS",
        "level": "beginner",
        "question": "Which property controls the space outside an element's border?",
        "options": ["padding", "margin", "border-spacing", "gap"],
        "correct_option": 1,
        "explanation": "Margin controls the space outside an element's border."
    },
    {
        "skill": "CSS",
        "level": "beginner",
        "question": "Which CSS property makes text bold?",
        "options": ["font-weight", "font-size", "font-family", "text-decoration"],
        "correct_option": 0,
        "explanation": "The font-weight property controls the thickness of text."
    },
    {
        "skill": "CSS",
        "level": "beginner",
        "question": "Which value of the position property places an element relative to the browser viewport?",
        "options": ["static", "relative", "absolute", "fixed"],
        "correct_option": 3,
        "explanation": "position: fixed positions an element relative to the viewport in the usual case."
    },

    # ==========================================
    # CSS - ADDITIONAL 5 MEDIUM QUESTIONS
    # ==========================================

    {
        "skill": "CSS",
        "level": "intermediate",
        "question": "In the CSS box model, what does box-sizing: border-box do?",
        "options": ["Excludes padding from the element width", "Includes padding and border within the specified width and height", "Removes the element's border", "Makes every element inline"],
        "correct_option": 1,
        "explanation": "With border-box, the declared width and height include content, padding, and border."
    },
    {
        "skill": "CSS",
        "level": "intermediate",
        "question": "Which Flexbox property controls alignment along the main axis?",
        "options": ["align-items", "justify-content", "align-content", "flex-wrap"],
        "correct_option": 1,
        "explanation": "justify-content distributes items along the main axis."
    },
    {
        "skill": "CSS",
        "level": "intermediate",
        "question": "Which CSS unit is relative to the font size of the root element?",
        "options": ["em", "rem", "vw", "px"],
        "correct_option": 1,
        "explanation": "rem is relative to the root element's font size."
    },
    {
        "skill": "CSS",
        "level": "intermediate",
        "question": "Which pseudo-class applies styles when a user points to an element with a mouse?",
        "options": ["::before", ":hover", ":first-line", "::after"],
        "correct_option": 1,
        "explanation": ":hover matches an element while it is being pointed at by a pointing device."
    },
    {
        "skill": "CSS",
        "level": "intermediate",
        "question": "What is the purpose of a media query?",
        "options": ["To load audio files", "To apply styles based on device or viewport conditions", "To create CSS variables", "To animate images automatically"],
        "correct_option": 1,
        "explanation": "Media queries apply CSS rules when specified media features or conditions match."
    },

    # ==========================================
    # CSS - ADDITIONAL 5 HARD QUESTIONS
    # ==========================================

    {
        "skill": "CSS",
        "level": "advanced",
        "question": "Which selector has the highest specificity?",
        "options": ["div", ".card", "#main", "*"],
        "correct_option": 2,
        "explanation": "An ID selector has greater specificity than a class or type selector."
    },
    {
        "skill": "CSS",
        "level": "advanced",
        "question": "What does the CSS contain property help control?",
        "options": ["How an element's rendering affects parts of the page outside its subtree", "The font used by an element", "The order of CSS imports", "The color of scrollbars"],
        "correct_option": 0,
        "explanation": "CSS containment can isolate layout, style, or paint effects to improve rendering performance."
    },
    {
        "skill": "CSS",
        "level": "advanced",
        "question": "What is the main difference between auto-fit and auto-fill in CSS Grid?",
        "options": ["auto-fit collapses empty repeated tracks where possible, while auto-fill preserves them", "auto-fill always creates one column", "auto-fit disables responsive layouts", "There is no difference"],
        "correct_option": 0,
        "explanation": "auto-fit collapses empty tracks after placement, while auto-fill keeps the tracks available."
    },
    {
        "skill": "CSS",
        "level": "advanced",
        "question": "What does the will-change property communicate to the browser?",
        "options": ["That an element should always be hidden", "That certain properties are expected to change, allowing possible rendering optimizations", "That a stylesheet must be reloaded", "That an element cannot be animated"],
        "correct_option": 1,
        "explanation": "will-change hints at upcoming changes, but excessive use can waste resources."
    },
    {
        "skill": "CSS",
        "level": "advanced",
        "question": "What does the minmax() function do in CSS Grid?",
        "options": ["Defines a track size with minimum and maximum constraints", "Sets the minimum font size only", "Creates a fixed number of columns", "Changes an element's stacking order"],
        "correct_option": 0,
        "explanation": "minmax() specifies a size range for a grid track."
    },



    # ==========================================
    # HTML - ADDITIONAL 5 EASY QUESTIONS
    # ==========================================

    {
        "skill": "HTML",
        "level": "beginner",
        "question": "Which HTML element is used to create a hyperlink?",
        "options": ["<link>", "<a>", "<href>", "<url>"],
        "correct_option": 1,
        "explanation": "The anchor element <a> creates hyperlinks using the href attribute."
    },
    {
        "skill": "HTML",
        "level": "beginner",
        "question": "Which HTML element represents the largest heading by default?",
        "options": ["<heading>", "<h6>", "<h1>", "<head>"],
        "correct_option": 2,
        "explanation": "The h1 element represents the highest-level heading."
    },
    {
        "skill": "HTML",
        "level": "beginner",
        "question": "Which attribute provides alternative text for an image?",
        "options": ["src", "title", "alt", "name"],
        "correct_option": 2,
        "explanation": "The alt attribute provides alternative text for an image."
    },
    {
        "skill": "HTML",
        "level": "beginner",
        "question": "Which element creates an unordered list?",
        "options": ["<ol>", "<ul>", "<li>", "<list>"],
        "correct_option": 1,
        "explanation": "The ul element creates a bulleted unordered list."
    },
    {
        "skill": "HTML",
        "level": "beginner",
        "question": "Which HTML element defines a paragraph?",
        "options": ["<para>", "<text>", "<p>", "<paragraph>"],
        "correct_option": 2,
        "explanation": "The p element represents a paragraph."
    },

    # ==========================================
    # HTML - ADDITIONAL 5 MEDIUM QUESTIONS
    # ==========================================

    {
        "skill": "HTML",
        "level": "intermediate",
        "question": "Which attribute connects a label to a form input?",
        "options": ["name", "for", "target", "action"],
        "correct_option": 1,
        "explanation": "The label's for attribute should match the input's id."
    },
    {
        "skill": "HTML",
        "level": "intermediate",
        "question": "Which element is used to embed another webpage inside the current page?",
        "options": ["<embed-page>", "<frame>", "<iframe>", "<object-page>"],
        "correct_option": 2,
        "explanation": "The iframe element embeds another browsing context, commonly another webpage."
    },
    {
        "skill": "HTML",
        "level": "intermediate",
        "question": "Which input type provides a control for selecting a date?",
        "options": ["datetime", "calendar", "date", "day"],
        "correct_option": 2,
        "explanation": "The input type date provides a date-selection control."
    },
    {
        "skill": "HTML",
        "level": "intermediate",
        "question": "Which semantic HTML element represents the main content of a document?",
        "options": ["<section>", "<main>", "<aside>", "<header>"],
        "correct_option": 1,
        "explanation": "The main element identifies the dominant content of the document."
    },
    {
        "skill": "HTML",
        "level": "intermediate",
        "question": "What does the required attribute do on a form control?",
        "options": ["Makes the field read-only", "Prevents submission when the field is empty or invalid", "Hides the field", "Automatically fills the field"],
        "correct_option": 1,
        "explanation": "The required attribute enables browser validation that the field must have a valid value."
    },

    # ==========================================
    # HTML - ADDITIONAL 5 HARD QUESTIONS
    # ==========================================

    {
        "skill": "HTML",
        "level": "advanced",
        "question": "What is the purpose of the defer attribute on an external classic script?",
        "options": ["It executes the script before HTML parsing", "It downloads the script in parallel and executes it after parsing, before DOMContentLoaded", "It prevents the script from executing", "It converts the script into a module"],
        "correct_option": 1,
        "explanation": "A deferred classic script downloads in parallel and executes after document parsing."
    },
    {
        "skill": "HTML",
        "level": "advanced",
        "question": "Which attribute helps browsers select an appropriate image from multiple responsive image sources?",
        "options": ["srcset", "altset", "imgsize", "responsive"],
        "correct_option": 0,
        "explanation": "The srcset attribute provides multiple image candidates for browser selection."
    },
    {
        "skill": "HTML",
        "level": "advanced",
        "question": "What is the purpose of the aria-describedby attribute?",
        "options": ["It changes an element's visual appearance", "It associates an element with text that describes it", "It creates a keyboard shortcut", "It disables screen readers"],
        "correct_option": 1,
        "explanation": "aria-describedby references one or more elements that provide descriptive information."
    },
    {
        "skill": "HTML",
        "level": "advanced",
        "question": "Which attribute on a form element specifies the URL that receives submitted form data?",
        "options": ["method", "target", "action", "enctype"],
        "correct_option": 2,
        "explanation": "The action attribute specifies the URL to which form data is submitted."
    },
    {
        "skill": "HTML",
        "level": "advanced",
        "question": "What is the primary purpose of the HTML template element?",
        "options": ["To immediately display hidden content", "To hold inert HTML content that can be cloned and inserted later", "To load an external stylesheet", "To define the page's metadata"],
        "correct_option": 1,
        "explanation": "The template element stores HTML content that is not rendered until it is activated through scripting."
    },




]


class Command(BaseCommand):
    help = "Seed the skill assessment question bank"

    def handle(self, *args, **options):
        created_count = 0

        for question_data in QUESTIONS:
            _, created = SkillQuestion.objects.get_or_create(
                skill=question_data["skill"],
                level=question_data["level"],
                question=question_data["question"],
                defaults=question_data,
            )

            if created:
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Question bank seeded successfully. "
                f"{created_count} new questions added."
            )
        )




from django.core.management.base import BaseCommand
from django.db import transaction

from careers.models import CareerDomain, CareerSkill


CATALOGUE = {
    "Python Developer": [
        "Python", "Django",
    ],
    "Java Developer": [
        "Java", "Spring Boot",
    ],
    "Frontend Developer": [
        "HTML", "CSS", "JavaScript", "React",
    ],
    "Backend Developer": [
        "Python", "Django", "Java", "Spring Boot",
        "Node.js", "REST APIs", "SQL",
    ],
    "Full Stack Developer": [
        "HTML", "CSS", "JavaScript", "React",
        "Node.js", "Python", "Django", "SQL",
    ],
    "Mobile App Developer": [
        "Kotlin", "Flutter", "Firebase",
    ],
    "Data Analyst": [
        "SQL", "Excel", "Power BI", "Tableau", "Statistics",
    ],
    "Data Scientist": [
        "Python", "Statistics", "Pandas", "NumPy",
        "Machine Learning", "Scikit-learn",
    ],
    "Machine Learning Engineer": [
        "Python", "Machine Learning", "Scikit-learn",
        "TensorFlow", "PyTorch",
    ],
    "AI / Generative AI Engineer": [
        "Python", "NLP", "LLMs", "Prompt Engineering",
    ],
    "Cloud Engineer": [
        "AWS", "Azure", "Linux", "Networking",
    ],
    "DevOps Engineer": [
        "Linux", "Git", "Docker", "Kubernetes", "AWS",
    ],
    "Cybersecurity Analyst": [
        "Linux", "Networking", "SQL",
    ],
    "QA Automation Engineer": [
        "Manual Testing", "Selenium", "API Testing",
        "JavaScript", "SQL",
    ],
    "Database Developer / Administrator": [
        "SQL", "PostgreSQL", "MySQL", "MongoDB",
    ],



# JAVA - BEGINNER
{
    "skill": "Java",
    "level": "beginner",
    "question": "Which keyword is used to inherit a class in Java?",
    "options": ["implements", "extends", "inherits", "super"],
    "correct_option": 1,
    "explanation": "The extends keyword establishes class inheritance in Java."
},

# JAVA - ADVANCED
{
    "skill": "Java",
    "level": "advanced",
    "question": "Which interface allows an object to define its natural ordering in Java?",
    "options": ["Comparator", "Comparable", "Iterable", "Serializable"],
    "correct_option": 1,
    "explanation": "Comparable defines natural ordering through the compareTo method."
},

# SQL - ADVANCED
{
    "skill": "SQL",
    "level": "advanced",
    "question": "Which SQL clause is used to filter groups after aggregate calculations?",
    "options": ["WHERE", "ORDER BY", "HAVING", "DISTINCT"],
    "correct_option": 2,
    "explanation": "HAVING filters grouped results, often using aggregate functions."
},

# JAVASCRIPT - BEGINNER
{
    "skill": "JavaScript",
    "level": "beginner",
    "question": "Which keyword declares a block-scoped variable that cannot be reassigned?",
    "options": ["var", "let", "const", "static"],
    "correct_option": 2,
    "explanation": "const declares a block-scoped binding that cannot be reassigned."
},

# JAVASCRIPT - BEGINNER
{
    "skill": "JavaScript",
    "level": "beginner",
    "question": "Which array method removes the last element and returns it?",
    "options": ["shift()", "pop()", "slice()", "unshift()"],
    "correct_option": 1,
    "explanation": "pop() removes and returns the last array element."
},

# JAVASCRIPT - INTERMEDIATE
{
    "skill": "JavaScript",
    "level": "intermediate",
    "question": "What does Promise.all() do?",
    "options": [
        "Runs promises one after another",
        "Waits for all promises to fulfill or rejects when one rejects",
        "Converts a promise into a callback",
        "Cancels all pending promises"
    ],
    "correct_option": 1,
    "explanation": "Promise.all() fulfills with all results when every input fulfills, and rejects if an input rejects."
},

# CSS - BEGINNER
{
    "skill": "CSS",
    "level": "beginner",
    "question": "Which CSS property controls the space between the content and its border?",
    "options": ["margin", "padding", "outline", "gap"],
    "correct_option": 1,
    "explanation": "Padding creates space between an element's content and its border."
},

# CSS - ADVANCED
{
    "skill": "CSS",
    "level": "advanced",
    "question": "Which CSS feature allows a custom property to be reused throughout a stylesheet?",
    "options": ["CSS variables", "Media fragments", "Pseudo-elements", "Keyframes"],
    "correct_option": 0,
    "explanation": "Custom properties declared with --name can be reused with var()."
},

# HTML - BEGINNER
{
    "skill": "HTML",
    "level": "beginner",
    "question": "Which attribute specifies the destination URL of an anchor element?",
    "options": ["src", "action", "href", "target"],
    "correct_option": 2,
    "explanation": "The href attribute specifies the hyperlink destination."
},

}



class Command(BaseCommand):
    help = "Seed and link the skill assessment question bank"

    def handle(self, *args, **options):
        from collections import Counter
        from django.db import transaction
        from careers.models import CareerSkill, SkillQuestion

        # Validate question distribution before inserting anything.
        counts = Counter(
            (item["skill"], item["level"])
            for item in QUESTIONS
        )

        expected_levels = [
            "beginner",
            "intermediate",
            "advanced",
        ]

        skills = set(item["skill"] for item in QUESTIONS)

        for skill in skills:
            for level in expected_levels:
                total = counts[(skill, level)]

                if total != 15:
                    self.stdout.write(
                        self.style.ERROR(
                            f"{skill} / {level}: expected 15, found {total}"
                        )
                    )
                    return

        created_count = 0
        linked_count = 0

        with transaction.atomic():
            for question_data in QUESTIONS:
                skill_obj = CareerSkill.objects.get(
                    name=question_data["skill"]
                )

                defaults = {
                    **question_data,
                    "career_skill": skill_obj,
                }

                question, created = SkillQuestion.objects.get_or_create(
                    skill=question_data["skill"],
                    level=question_data["level"],
                    question=question_data["question"],
                    defaults=defaults,
                )

                if created:
                    created_count += 1

                elif question.career_skill_id is None:
                    question.career_skill = skill_obj
                    question.save(update_fields=["career_skill"])
                    linked_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeding completed! "
                f"{created_count} new questions added, "
                f"{linked_count} existing questions linked."
            )
        )
