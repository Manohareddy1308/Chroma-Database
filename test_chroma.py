import chromadb

# ==============================================================================
#   HELPER FUNCTION to print the state of the collection neatly
# ==============================================================================
def print_collection_state(collection, title="Current Collection State"):
    """Prints a neat summary of the collection's contents."""
    print(f"\n--- {title} ---")
    try:
        count = collection.count()
        if count == 0:
            print("📭 Collection is empty.")
            print("-" * (len(title) + 8))
            return
        
        print(f"Total items: {count}")
        # Get all items to display them
        data = collection.get(limit=count)  #get() -->to retrieve items from collection
        
        for i in range(len(data['ids'])):
            print(f"  - ID: {data['ids'][i]}, Meta: {data['metadatas'][i]}, Doc: \"{data['documents'][i]}\"")
    except Exception as e:
        print(f"Could not get collection state: {e}")
    print("-" * (len(title) + 8))

# ==============================================================================
#   MAIN DEMONSTRATION SCRIPT
# ==============================================================================
def main():
    """A demonstration of all major ChromaDB CRUD functions."""
    print("🚀 Starting ChromaDB CRUD Functions Deep Dive 🚀")

    # --- SETUP: Connect to a fresh, in-memory database ---
    client = chromadb.Client()  #create a new client to communicate with chroma db

    # Clean up previous runs for a fresh start
    collection_name = "language_guide"
    if collection_name in [c.name for c in client.list_collections()]:
        client.delete_collection(name=collection_name)# delete the collection name if exists before starting 

    # Create our collection
    lang_collection = client.create_collection(name=collection_name)
    print(f"✅ Fresh collection '{collection_name}' is ready.")

    # ----------------------------------------------------------------------
    #   1. CREATE Operations: Using add() and upsert()
    # ----------------------------------------------------------------------
    print("\n\n# === SECTION 1: CREATE Operations === #")
    
    # [1.1] Using .add() to insert new, unique documents
    # .add() will raise an error if an ID already exists.
    print("\n[1.1] Creating initial items with .add()...")
    lang_collection.add(
        ids=["py", "js", "go"],
        documents=[
            "Python is a high-level, general-purpose programming language.",
            "JavaScript is a language of the Web, used for frontend development.",
            "Go is a statically typed, compiled language designed at Google."
        ],
        metadatas=[
            {"type": "interpreted", "year": 1991},
            {"type": "interpreted", "year": 1995},
            {"type": "compiled", "year": 2009}
        ]
    )
    print("✅ Added 3 initial languages.")
    print_collection_state(lang_collection, "State after initial .add()")
    
    # [1.2] Using .upsert() to create a new document
    # .upsert() creates a document if the ID is new. or update if exists
    print("\n[1.2] Creating a new item ('rust') with .upsert()...")
    lang_collection.upsert(
        ids=["rust"],
        documents=["Rust is a multi-paradigm, general-purpose language focused on safety."],
        metadatas=[{"type": "compiled", "year": 2010}]
    )
    print("✅ 'rust' did not exist, so .upsert() created it.")
    print_collection_state(lang_collection, "State after upserting 'rust'")

    # ----------------------------------------------------------------------
    #   2. READ Operations: Using count(), peek(), get(), and query()
    # ----------------------------------------------------------------------
    print("\n\n# === SECTION 2: READ Operations === #")

    print(f"\n[2.1] .count(): Total languages in the guide: {lang_collection.count()}")

    print("\n[2.2] .peek(): A quick preview of the first 2 items...")
    print(lang_collection.peek(limit=2))
    
    print("\n[2.3] .get(): Fetching specific items by their IDs ('py', 'go')...")
    print(lang_collection.get(ids=["py", "go"]))
    
    print("\n[2.4] .query(): Searching for a language semantically...")
    question = "a language for web browsers"
    print(f"❓ Query: '{question}'")
    results = lang_collection.query(query_texts=[question], n_results=1)
    print(f"✅ Best Match: '{results['documents'][0][0]}'")

    # ----------------------------------------------------------------------
    #   3. UPDATE Operations: Using update() and upsert()
    # ----------------------------------------------------------------------
    print("\n\n# === SECTION 3: UPDATE Operations === #")

    # [3.1] Using .update() to modify an existing document
    # .update() will raise an error if the ID does not exist.
    print("\n[3.1] The 'go' language info is outdated. Updating with .update()...")
    lang_collection.update(
        ids=["go"],
        metadatas=[{"type": "compiled", "year": 2009, "by": "Google"}] # Added 'by' field
    )
    print("✅ 'go' was successfully updated.")
    print_collection_state(lang_collection, "State after .update()")

    # [3.2] Using .upsert() to modify an existing document
    # .upsert() updates the document because the ID already exists.
    print("\n[3.2] The 'js' info needs an update. Using .upsert()...")
    lang_collection.upsert(
        ids=["js"],
        documents=["JavaScript is a core technology of the Web for creating interactive websites."]
    )
    print("✅ 'js' existed, so .upsert() updated it.")
    print_collection_state(lang_collection, "State after upserting 'js'")

    # ----------------------------------------------------------------------
    #   4. DELETE Operations: Using IDs and where filters
    # ----------------------------------------------------------------------
    print("\n\n# === SECTION 4: DELETE Operations === #")
    
    # [4.1] Deleting a specific item by its ID
    print("\n[4.1] Deleting 'go' by ID...")
    lang_collection.delete(ids=["go"])
    print("✅ 'go' was deleted.")
    print_collection_state(lang_collection, "State after deleting by ID")

    # [4.2] Deleting items using a 'where' filter
    print("\n[4.2] Deleting all 'interpreted' languages with a where filter...")
    # This will delete any document where the metadata 'type' is 'interpreted'
    lang_collection.delete(where={"type": "interpreted"})
    print("✅ Delete command sent for all 'interpreted' languages.")
    print_collection_state(lang_collection, "State after deleting by where filter")
    
    print("\n🎉 All functions demonstrated successfully! 🎉")


if __name__ == "__main__":
    main()