"""
Complete RAG (Retrieval Augmented Generation) Implementation
Production-ready system for file context integration
"""

import numpy as np
import faiss
import pickle
import json
import hashlib
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any, Optional, Tuple
from dataclasses import dataclass
import logging

# Optional dependencies with fallbacks
try:
    from sentence_transformers import SentenceTransformer
    HAS_SENTENCE_TRANSFORMERS = True
except ImportError:
    HAS_SENTENCE_TRANSFORMERS = False
    print("Warning: sentence-transformers not available. Install with: pip install sentence-transformers")

try:
    import PyPDF2
    HAS_PDF_SUPPORT = True
except ImportError:
    HAS_PDF_SUPPORT = False
    print("Warning: PyPDF2 not available. Install with: pip install PyPDF2")

try:
    import docx
    HAS_DOCX_SUPPORT = True
except ImportError:
    HAS_DOCX_SUPPORT = False
    print("Warning: python-docx not available. Install with: pip install python-docx")

@dataclass
class DocumentChunk:
    """Represents a chunk of processed document"""
    content: str
    source_file: str
    chunk_id: int
    file_type: str
    metadata: Dict[str, Any]
    embedding: Optional[np.ndarray] = None
    created_at: str = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().isoformat()

class DocumentProcessor:
    """Handles processing of multiple document formats"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.processors = {
            '.txt': self._process_text,
            '.md': self._process_markdown,
            '.py': self._process_code,
            '.js': self._process_code,
            '.ts': self._process_code,
            '.html': self._process_html,
            '.json': self._process_json,
            '.csv': self._process_csv,
        }
        
        # Add PDF support if available
        if HAS_PDF_SUPPORT:
            self.processors['.pdf'] = self._process_pdf
        
        # Add DOCX support if available
        if HAS_DOCX_SUPPORT:
            self.processors.update({
                '.docx': self._process_docx,
                '.doc': self._process_docx
            })
    
    def process_file(self, file_path: str, chunk_size: int = 1000, 
                     overlap: int = 100) -> List[DocumentChunk]:
        """Process a file into DocumentChunk objects"""
        path = Path(file_path)
        
        if not path.exists():
            self.logger.error(f"File not found: {file_path}")
            return []
        
        if path.suffix.lower() not in self.processors:
            self.logger.warning(f"Unsupported file type: {path.suffix}")
            return []
        
        try:
            processor = self.processors[path.suffix.lower()]
            content = processor(str(path))
            
            if not content.strip():
                self.logger.warning(f"No content extracted from {file_path}")
                return []
            
            # Split content into chunks with overlap
            chunks = self._create_overlapping_chunks(content, chunk_size, overlap)
            
            # Create DocumentChunk objects
            document_chunks = []
            for i, chunk_content in enumerate(chunks):
                chunk = DocumentChunk(
                    content=chunk_content,
                    source_file=path.name,
                    chunk_id=i,
                    file_type=path.suffix.lower(),
                    metadata={
                        'file_path': str(path),
                        'file_size': path.stat().st_size,
                        'total_chunks': len(chunks),
                        'word_count': len(chunk_content.split()),
                        'char_count': len(chunk_content)
                    }
                )
                document_chunks.append(chunk)
            
            self.logger.info(f"Processed {path.name} into {len(chunks)} chunks")
            return document_chunks
            
        except Exception as e:
            self.logger.error(f"Error processing {file_path}: {str(e)}")
            return []
    
    def _process_text(self, file_path: str) -> str:
        """Process plain text files"""
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    
    def _process_markdown(self, file_path: str) -> str:
        """Process Markdown files, preserving structure"""
        content = self._process_text(file_path)
        # Add metadata about markdown structure
        return f"[Markdown Document]\n{content}"
    
    def _process_code(self, file_path: str) -> str:
        """Process code files with syntax context"""
        content = self._process_text(file_path)
        language = Path(file_path).suffix[1:]  # Remove dot
        return f"[{language.upper()} Code File]\n```{language}\n{content}\n```"
    
    def _process_html(self, file_path: str) -> str:
        """Process HTML files, extracting text content"""
        try:
            from bs4 import BeautifulSoup
            with open(file_path, 'r', encoding='utf-8') as f:
                soup = BeautifulSoup(f.read(), 'html.parser')
            return soup.get_text(separator='\n', strip=True)
        except ImportError:
            # Fallback without BeautifulSoup
            content = self._process_text(file_path)
            return f"[HTML Document - Raw]\n{content}"
    
    def _process_json(self, file_path: str) -> str:
        """Process JSON files with structure preservation"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return f"[JSON Document]\n{json.dumps(data, indent=2)}"
        except json.JSONDecodeError:
            return self._process_text(file_path)
    
    def _process_csv(self, file_path: str) -> str:
        """Process CSV files with basic structure info"""
        try:
            import pandas as pd
            df = pd.read_csv(file_path, nrows=100)  # Limit rows for context
            return f"[CSV Document - {df.shape[0]} rows, {df.shape[1]} columns]\n{df.to_string()}"
        except ImportError:
            return self._process_text(file_path)
    
    def _process_pdf(self, file_path: str) -> str:
        """Process PDF files"""
        if not HAS_PDF_SUPPORT:
            return f"[PDF Document - Processing not available]\nFile: {Path(file_path).name}"
        
        text_content = []
        try:
            with open(file_path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                for page_num, page in enumerate(reader.pages):
                    page_text = page.extract_text()
                    if page_text.strip():
                        text_content.append(f"[Page {page_num + 1}]\n{page_text}")
            
            return "[PDF Document]\n" + "\n\n".join(text_content)
        except Exception as e:
            return f"[PDF Document - Error reading: {str(e)}]"
    
    def _process_docx(self, file_path: str) -> str:
        """Process DOCX files"""
        if not HAS_DOCX_SUPPORT:
            return f"[DOCX Document - Processing not available]\nFile: {Path(file_path).name}"
        
        try:
            doc = docx.Document(file_path)
            paragraphs = [paragraph.text for paragraph in doc.paragraphs if paragraph.text.strip()]
            return "[DOCX Document]\n" + "\n".join(paragraphs)
        except Exception as e:
            return f"[DOCX Document - Error reading: {str(e)}]"
    
    def _create_overlapping_chunks(self, text: str, chunk_size: int, 
                                 overlap: int) -> List[str]:
        """Create overlapping text chunks for better context preservation"""
        if len(text) <= chunk_size:
            return [text]
        
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + chunk_size
            
            # Try to break at sentence boundaries
            if end < len(text):
                # Look for sentence endings within the last 100 characters
                search_start = max(end - 100, start + chunk_size // 2)
                sentence_end = max(
                    text.rfind('. ', search_start, end),
                    text.rfind('! ', search_start, end),
                    text.rfind('? ', search_start, end)
                )
                
                if sentence_end > search_start:
                    end = sentence_end + 1
            
            chunk = text[start:end].strip()
            if chunk:
                chunks.append(chunk)
            
            # Move start position with overlap
            start = end - overlap
            if start >= len(text):
                break
        
        return chunks

class VectorStore:
    """FAISS-based vector storage for document embeddings"""
    
    def __init__(self, dimension: int = 384):
        self.dimension = dimension
        self.index = faiss.IndexFlatIP(dimension)  # Inner product for cosine similarity
        self.document_map = {}  # Maps FAISS index to DocumentChunk
        self.document_hashes = set()  # Prevent duplicate documents
    
    def add_documents(self, chunks: List[DocumentChunk], embeddings: np.ndarray):
        """Add documents with their embeddings to the vector store"""
        if embeddings.shape[0] != len(chunks):
            raise ValueError("Number of embeddings must match number of chunks")
        
        # Normalize embeddings for cosine similarity
        faiss.normalize_L2(embeddings)
        
        # Add to FAISS index
        start_idx = self.index.ntotal
        self.index.add(embeddings.astype('float32'))
        
        # Update document mapping
        for i, chunk in enumerate(chunks):
            # Create unique hash for deduplication
            content_hash = hashlib.sha256(chunk.content.encode()).hexdigest()
            
            if content_hash not in self.document_hashes:
                self.document_map[start_idx + i] = chunk
                chunk.embedding = embeddings[i]
                self.document_hashes.add(content_hash)
    
    def search(self, query_embedding: np.ndarray, k: int = 10, 
              min_similarity: float = 0.0) -> List[Tuple[DocumentChunk, float]]:
        """Search for similar documents"""
        if self.index.ntotal == 0:
            return []
        
        # Normalize query embedding
        query_embedding = query_embedding.copy()
        faiss.normalize_L2(query_embedding.reshape(1, -1))
        
        # Search
        similarities, indices = self.index.search(query_embedding.reshape(1, -1), k)
        
        results = []
        for similarity, idx in zip(similarities[0], indices[0]):
            if idx in self.document_map and similarity >= min_similarity:
                chunk = self.document_map[idx]
                results.append((chunk, float(similarity)))
        
        return results
    
    def save(self, file_path: str):
        """Save vector store to disk"""
        # Save FAISS index
        faiss.write_index(self.index, f"{file_path}.faiss")
        
        # Save document mapping
        serializable_map = {}
        for idx, chunk in self.document_map.items():
            serializable_map[idx] = {
                'content': chunk.content,
                'source_file': chunk.source_file,
                'chunk_id': chunk.chunk_id,
                'file_type': chunk.file_type,
                'metadata': chunk.metadata,
                'created_at': chunk.created_at
            }
        
        with open(f"{file_path}.pkl", 'wb') as f:
            pickle.dump({
                'document_map': serializable_map,
                'document_hashes': self.document_hashes,
                'dimension': self.dimension
            }, f)
    
    def load(self, file_path: str):
        """Load vector store from disk"""
        # Load FAISS index
        self.index = faiss.read_index(f"{file_path}.faiss")
        
        # Load document mapping
        with open(f"{file_path}.pkl", 'rb') as f:
            data = pickle.load(f)
        
        self.document_hashes = data['document_hashes']
        self.dimension = data['dimension']
        
        # Reconstruct document mapping
        self.document_map = {}
        for idx, chunk_data in data['document_map'].items():
            chunk = DocumentChunk(
                content=chunk_data['content'],
                source_file=chunk_data['source_file'],
                chunk_id=chunk_data['chunk_id'],
                file_type=chunk_data['file_type'],
                metadata=chunk_data['metadata'],
                created_at=chunk_data['created_at']
            )
            self.document_map[idx] = chunk

class RAGSystem:
    """Complete RAG system with document processing and retrieval"""
    
    def __init__(self, model_name: str = 'all-MiniLM-L6-v2', 
                 storage_path: str = './rag_storage'):
        if not HAS_SENTENCE_TRANSFORMERS:
            raise ImportError("sentence-transformers required. Install with: pip install sentence-transformers")
        
        self.model = SentenceTransformer(model_name)
        self.processor = DocumentProcessor()
        self.vector_store = VectorStore(self.model.get_sentence_embedding_dimension())
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(exist_ok=True)
        
        # Setup logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
        # Try to load existing vector store
        self._load_if_exists()
    
    def ingest_file(self, file_path: str, chunk_size: int = 1000) -> bool:
        """Ingest a single file into the RAG system"""
        chunks = self.processor.process_file(file_path, chunk_size)
        
        if not chunks:
            return False
        
        # Generate embeddings
        texts = [chunk.content for chunk in chunks]
        try:
            embeddings = self.model.encode(texts, show_progress_bar=False)
        except Exception as e:
            self.logger.error(f"Error generating embeddings: {str(e)}")
            return False
        
        # Add to vector store
        self.vector_store.add_documents(chunks, embeddings)
        
        # Save updated store
        self._save()
        
        self.logger.info(f"Ingested {len(chunks)} chunks from {Path(file_path).name}")
        return True
    
    def ingest_directory(self, directory_path: str, 
                        file_patterns: List[str] = None,
                        recursive: bool = True) -> Dict[str, int]:
        """Ingest all files in a directory"""
        directory = Path(directory_path)
        if not directory.exists():
            raise ValueError(f"Directory does not exist: {directory_path}")
        
        # Default file patterns
        if file_patterns is None:
            file_patterns = ['*.txt', '*.md', '*.py', '*.js', '*.json', 
                           '*.html', '*.pdf', '*.docx', '*.csv']
        
        # Find files
        all_files = []
        for pattern in file_patterns:
            if recursive:
                all_files.extend(directory.rglob(pattern))
            else:
                all_files.extend(directory.glob(pattern))
        
        # Process files
        results = {'successful': 0, 'failed': 0, 'skipped': 0}
        
        for file_path in all_files:
            try:
                if self.ingest_file(str(file_path)):
                    results['successful'] += 1
                else:
                    results['skipped'] += 1
            except Exception as e:
                self.logger.error(f"Failed to ingest {file_path}: {str(e)}")
                results['failed'] += 1
        
        self.logger.info(f"Directory ingestion complete: {results}")
        return results
    
    def query(self, query_text: str, k: int = 5, 
             min_similarity: float = 0.3) -> List[Dict[str, Any]]:
        """Query the RAG system for relevant documents"""
        if self.vector_store.index.ntotal == 0:
            return []
        
        # Generate query embedding
        query_embedding = self.model.encode([query_text])
        
        # Search
        results = self.vector_store.search(query_embedding, k, min_similarity)
        
        # Format results
        formatted_results = []
        for chunk, similarity in results:
            formatted_results.append({
                'content': chunk.content,
                'source_file': chunk.source_file,
                'similarity_score': similarity,
                'file_type': chunk.file_type,
                'metadata': chunk.metadata,
                'chunk_id': chunk.chunk_id
            })
        
        return formatted_results
    
    def create_context_prompt(self, query: str, max_context_length: int = 4000) -> str:
        """Create a context-rich prompt for AI interaction"""
        relevant_docs = self.query(query)
        
        if not relevant_docs:
            return f"""<context>No relevant documents found in knowledge base.</context>

<query>{query}</query>

Please answer based on your general knowledge."""
        
        # Build context within token limit
        context_parts = []
        current_length = 0
        
        for i, doc in enumerate(relevant_docs):
            source_info = f"Source: {doc['source_file']} (similarity: {doc['similarity_score']:.3f})"
            content_preview = doc['content'][:500] + "..." if len(doc['content']) > 500 else doc['content']
            
            context_entry = f"""
Document {i+1} - {source_info}
{content_preview}
"""
            
            if current_length + len(context_entry) > max_context_length:
                break
            
            context_parts.append(context_entry)
            current_length += len(context_entry)
        
        context_prompt = f"""<context>
The following documents from your knowledge base are relevant to this query:

{''.join(context_parts)}
</context>

<query>{query}</query>

Please answer the query using the provided context. Reference specific documents when relevant."""
        
        return context_prompt
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get statistics about the RAG system"""
        total_documents = self.vector_store.index.ntotal
        
        # Count files by type
        file_types = {}
        source_files = set()
        
        for chunk in self.vector_store.document_map.values():
            file_types[chunk.file_type] = file_types.get(chunk.file_type, 0) + 1
            source_files.add(chunk.source_file)
        
        return {
            'total_chunks': total_documents,
            'unique_files': len(source_files),
            'file_types': file_types,
            'vector_dimension': self.vector_store.dimension,
            'storage_path': str(self.storage_path)
        }
    
    def _save(self):
        """Save the vector store"""
        store_path = self.storage_path / "vector_store"
        self.vector_store.save(str(store_path))
    
    def _load_if_exists(self):
        """Load existing vector store if available"""
        store_path = self.storage_path / "vector_store"
        if store_path.with_suffix('.faiss').exists() and store_path.with_suffix('.pkl').exists():
            try:
                self.vector_store.load(str(store_path))
                self.logger.info(f"Loaded existing vector store with {self.vector_store.index.ntotal} documents")
            except Exception as e:
                self.logger.warning(f"Failed to load existing vector store: {str(e)}")

# Example usage and testing
if __name__ == "__main__":
    # Initialize RAG system
    rag = RAGSystem(storage_path="./example_rag_storage")
    
    # Example: Ingest some files
    print("RAG System Statistics:")
    stats = rag.get_statistics()
    for key, value in stats.items():
        print(f"  {key}: {value}")
    
    # Example: Query the system
    if rag.vector_store.index.ntotal > 0:
        query = "How do I implement authentication?"
        print(f"\nQuerying: '{query}'")
        results = rag.query(query, k=3)
        
        for i, result in enumerate(results, 1):
            print(f"\nResult {i}:")
            print(f"  Source: {result['source_file']}")
            print(f"  Similarity: {result['similarity_score']:.3f}")
            print(f"  Content preview: {result['content'][:200]}...")
        
        # Generate context prompt
        print("\n" + "="*50)
        print("CONTEXT PROMPT:")
        print("="*50)
        context_prompt = rag.create_context_prompt(query)
        print(context_prompt[:1000] + "..." if len(context_prompt) > 1000 else context_prompt)
    else:
        print("\nNo documents in knowledge base. Add some files first!")
        print("\nExample usage:")
        print("  rag.ingest_file('path/to/document.txt')")
        print("  rag.ingest_directory('path/to/docs/')")