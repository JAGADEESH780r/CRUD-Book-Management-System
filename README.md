# CRUD-Book-Management-System
# Exercise: Django MVT – CRUD Operations
## Name: jagadeesh c
## Ref no:  26019137
## Date:15/10/2026
**Title:** Book Management System

**Aim:** To develop a simple Book Management System using Django MVT architecture and perform CRUD operations using Django ORM.

**Problem Statement:**

Create a Django web application to manage book details. The application should allow users to add, view, update, and delete book records.

**Model Details:**

Create a `Book` model with the following fields:

1. `title` – CharField
2. `author` – CharField
3. `price` – IntegerField

**Tasks to Perform:**

1. Create a Django project and an application.
2. Define the `Book` model and perform database migrations.
3. Implement the Create operation to add new book details.
4. Implement the Read operation to display all books.
5. Implement the Update operation to modify a book's price.
6. Implement the Delete operation to remove a book record.
7. Configure URL routing and create the required HTML templates.
8. Test all CRUD operations in the browser.
   
**Program**

<!DOCTYPE html>
<html>
<head>
    <title>Book Management</title>
</head>
<body>

    <h1>Book Management System</h1>

    <a href="{% url 'add_book' %}">Add Book</a>

    <br><br>

    <table border="1" cellpadding="10">
        <tr>
            <th>Title</th>
            <th>Author</th>
            <th>Price</th>
            <th>Actions</th>
        </tr>

        {% for book in books %}
        <tr>
            <td>{{ book.title }}</td>
            <td>{{ book.author }}</td>
            <td>{{ book.price }}</td>
            <td>
                <a href="{% url 'update_book' book.id %}">
                    Update
                </a>

                <form method="POST"
                      action="{% url 'delete_book' book.id %}">
                    {% csrf_token %}
                    <button type="submit">Delete</button>
                </form>
            </td>
        </tr>
        {% endfor %}
    </table>

</body>
</html>
<!DOCTYPE html>
<html>
<head>
    <title>Book Form</title>
</head>
<body>

    <h1>Book Details</h1>

    <form method="POST">
        {% csrf_token %}

        {{ form.as_p }}

        <button type="submit">Save</button>
    </form>

    <br>

    <a href="{% url 'book_list' %}">Back</a>

</body>
</html>

**Output**
<img width="1920" height="1020" alt="Screenshot 2026-12-09 161602" src="https://github.com/user-attachments/assets/e6e56950-5c2d-4e57-a4bc-ed70ffcda120" />
<img width="1920" height="1020" alt="Screenshot 2026-12-09 161126" src="https://github.com/user-attachments/assets/77976c90-f522-4ee0-b645-bb9b6b5bdebc" />

**Expected Result:**

A working Django MVT application that performs Create, Read, Update, and Delete operations on book records using Django ORM.
