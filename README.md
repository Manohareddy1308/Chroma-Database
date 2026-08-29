# ChromaDB CRUD & Semantic Search 🔎

A Python-based demonstration project exploring **ChromaDB** and its core database operations, including CRUD functionality, metadata filtering, and semantic search.

## 📌 Project Overview

This project was developed as part of a DBMS case study to understand how a vector database can store documents and metadata and retrieve information based on semantic similarity.

The project uses a collection of programming-language documents to demonstrate different ChromaDB operations.

## ✨ Features

- Create and manage ChromaDB collections
- Insert documents using `add()`
- Insert or update documents using `upsert()`
- Retrieve collection size using `count()`
- Preview stored records using `peek()`
- Retrieve specific records using `get()`
- Perform semantic similarity searches using `query()`
- Update existing documents using `update()`
- Delete documents by ID
- Delete documents using metadata filters
- Display the current state of the collection

## 🛠️ Technologies Used

- **Python**
- **ChromaDB**

## 🧩 CRUD Operations Demonstrated

### Create

The project demonstrates document insertion using:

- `add()`
- `upsert()`

Example documents include information about Python, JavaScript, Go, and Rust.

### Read

The following operations are demonstrated:

- `count()`
- `peek()`
- `get()`
- `query()`

The `query()` operation performs semantic search. For example, the query:

> "a language for web browsers"

can retrieve the most relevant stored document.

### Update

Existing documents are modified using:

- `update()`
- `upsert()`

### Delete

Documents can be removed:

- Using their IDs
- Using metadata-based `where` filters

## 🔎 Semantic Search

One of the key concepts demonstrated in this project is semantic search.

Instead of searching only for an exact keyword, ChromaDB can compare the meaning of a query with stored documents and return the most relevant result.

Example:

```text
Query:
"a language for web browsers"

        ↓

ChromaDB semantic search

        ↓

Most relevant document:
JavaScript
