# Import the text splitter from langchain text splitters package
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_text(text):
    """
    Splits long text into smaller chunks so AI models can process them
    """

    # Create splitter object
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,   # max characters per chunk
        chunk_overlap=200  # overlap helps maintain context
    )

    # Split text into chunks
    chunks = splitter.split_text(text)

    return chunks