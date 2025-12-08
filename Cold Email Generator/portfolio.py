import pandas as pd
import chromadb
import uuid


class Portfolio:
    """
    Portfolio class handles:
    - Loading portfolio data from a CSV file
    - Storing the data inside ChromaDB as vector embeddings
    - Querying relevant tech stack links based on required skills
    """

    def __init__(
        self, file_path=r"D:\Langchain_Codebasics\05\01\app\resource\my_portfolio.csv"
    ):
        """
        Initialize Portfolio object.

        Parameters:
        - file_path: Path to the CSV file containing 'Techstack' and 'Links' columns.
        """

        self.file_path = file_path

        # Load CSV into pandas DataFrame
        self.data = pd.read_csv(file_path)

        # ChromaDB client – stores persistent embeddings in 'vectorstore' directory
        self.chroma_client = chromadb.PersistentClient("vectorstore")

        # Create or get a collection named 'portfolio'
        # A collection acts like a database table for embeddings
        self.collection = self.chroma_client.get_or_create_collection(name="portfolio")

    def load_portfolio(self):
        """
        Load portfolio data into ChromaDB only if not already loaded.

        Each row from the CSV is stored as:
        - document: the tech stack text
        - metadata: useful links related to that tech stack
        - id: a unique UUID for each entry
        """

        # If collection is empty, insert all rows
        if not self.collection.count():
            for _, row in self.data.iterrows():

                # Add the tech stack as a document into Chroma vector database
                self.collection.add(
                    documents=row["Techstack"],  # Text to embed
                    metadatas={"links": row["Links"]},  # Store additional info
                    ids=[str(uuid.uuid4())],  # Unique ID for each record
                )

    def query_links(self, skills):
        """
        Query relevant tech stack links based on a list of skills.

        Parameters:
        - skills: List of strings containing skills (query texts)

        Returns:
        - List of metadata dictionaries containing 'links'
        """

        # Query top 2 most similar documents
        # Returns metadata of matched items (links)
        return self.collection.query(query_texts=skills, n_results=2).get(
            "metadatas", []
        )
