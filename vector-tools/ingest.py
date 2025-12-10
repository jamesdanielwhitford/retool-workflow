#!/usr/bin/env ./venv/bin/python
import os
import shutil
import argparse
import tempfile
from git import Repo
from urllib.parse import urlparse
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import Chroma

# --- Configuration ---
VECTORSTORE_PATH = "vectorstore"
COLLECTION_NAME = "docs"
CHUNK_SIZE = 800
CHUNK_OVERLAP = 200
ALLOWED_EXTENSIONS = [".md", ".mdx", ".txt"]

# --- Helper Functions ---
def is_github_url(path):
    """Checks if the given path is a GitHub URL."""
    return urlparse(path).hostname == "github.com"

def handle_github_repo(url):
    """
    Clones a GitHub repository from a URL pointing to a specific folder,
    and returns the local path to that folder.
    """
    parsed_url = urlparse(url)
    path_parts = parsed_url.path.strip("/").split("/")
    
    if len(path_parts) < 4 or path_parts[2] != "tree":
        raise ValueError("Invalid GitHub folder URL. Expected format: https://github.com/<org>/<repo>/tree/<branch>/<folder>")

    org = path_parts[0]
    repo_name = path_parts[1]
    branch = path_parts[3]
    folder_path = "/".join(path_parts[4:])
    
    repo_url = f"https://github.com/{org}/{repo_name}.git"
    
    temp_dir = tempfile.mkdtemp()
    print(f"Cloning {repo_url} (branch: {branch}) into temporary directory {temp_dir}...")
    
    Repo.clone_from(repo_url, temp_dir, branch=branch, depth=1)
    
    local_docs_path = os.path.join(temp_dir, folder_path)
    
    if not os.path.isdir(local_docs_path):
        shutil.rmtree(temp_dir)
        raise FileNotFoundError(f"The folder '{folder_path}' was not found in the repository.")
        
    return local_docs_path, temp_dir

def load_documents(docs_path):
    """Loads documents from the specified directory."""
    print(f"Loading documents from: {docs_path}")
    
    # Create a glob pattern for all allowed file extensions
    glob_pattern = "**/*[{}]".format("".join(ALLOWED_EXTENSIONS))
    
    loader = DirectoryLoader(
        docs_path,
        glob=glob_pattern,
        loader_cls=TextLoader,
        recursive=True,
        show_progress=True,
        use_multithreading=True
    )
    documents = loader.load()
    print(f"Loaded {len(documents)} documents.")
    return documents

def split_documents(documents):
    """Splits documents into manageable chunks."""
    print("Splitting documents into chunks...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        length_function=len
    )
    chunks = text_splitter.split_documents(documents)
    print(f"Created {len(chunks)} chunks.")
    return chunks

def create_embeddings_and_store(chunks):
    """Creates embeddings and stores them in ChromaDB."""
    print("Creating embeddings and storing in ChromaDB...")
    
    embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
    
    for chunk in chunks:
        chunk.metadata["group"] = "sentry"

    if os.path.exists(VECTORSTORE_PATH):
        print(f"Removing existing vector store at {VECTORSTORE_PATH}...")
        shutil.rmtree(VECTORSTORE_PATH)

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        persist_directory=VECTORSTORE_PATH
    )
    print("Ingestion complete!")
    return vectorstore

def main():
    """Main function to run the ingestion process."""
    parser = argparse.ArgumentParser(description="Ingest documents from a local folder or a GitHub repository.")
    parser.add_argument("path", type=str, help="Path to a local folder or a GitHub URL to a specific folder (e.g., https://github.com/getsentry/sentry-docs/tree/master/docs).")
    args = parser.parse_args()

    temp_dir_to_clean = None
    docs_path = args.path

    try:
        if is_github_url(docs_path):
            docs_path, temp_dir_to_clean = handle_github_repo(docs_path)
        elif not os.path.isdir(docs_path):
            raise ValueError(f"The provided local path is not a valid directory: {docs_path}")

        documents = load_documents(docs_path)
        chunks = split_documents(documents)
        create_embeddings_and_store(chunks)
        
        print("\nIngestion process finished successfully.")
        print(f"Vector store created at: {VECTORSTORE_PATH}")
    except (ValueError, FileNotFoundError) as e:
        print(f"Error: {e}")
    finally:
        if temp_dir_to_clean:
            print(f"Cleaning up temporary directory: {temp_dir_to_clean}")
            shutil.rmtree(temp_dir_to_clean)

if __name__ == "__main__":
    main()
