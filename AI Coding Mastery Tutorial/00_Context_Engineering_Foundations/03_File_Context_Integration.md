# File Context Integration

*Screenshots, documents, and RAG systems for rich AI context*

## 🎯 Beyond Text: Rich Context Sources

While memory systems handle conversational context, file integration brings the real world into your AI interactions. This includes:

- **📸 Screenshots & Visual Context** - Show don't just tell
- **📄 Document Processing** - PDFs, docs, code files as context  
- **🔍 RAG (Retrieval Augmented Generation)** - Smart knowledge retrieval
- **🗂️ Multi-format Support** - Handle any file type intelligently

## 📸 Screenshot Integration

Screenshots are incredibly powerful for AI context—they show exactly what you're seeing, eliminating ambiguity.

### Visual Context Patterns

```python
import base64
from PIL import Image
import io
from typing import Dict, List, Optional

class ScreenshotProcessor:
    def __init__(self):
        self.supported_formats = {'.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp'}
        
    def process_screenshot(self, image_path: str, context: str = None) -> Dict:
        """Process screenshot for AI context"""
        try:
            with Image.open(image_path) as img:
                # Optimize image size for AI processing
                if img.width > 1920 or img.height > 1080:
                    img.thumbnail((1920, 1080), Image.Resampling.LANCZOS)
                
                # Convert to base64 for API transmission
                buffer = io.BytesIO()
                img.save(buffer, format='PNG', optimize=True)
                image_data = base64.b64encode(buffer.getvalue()).decode()
                
                return {
                    'type': 'screenshot',
                    'format': 'base64_png',
                    'data': image_data,
                    'dimensions': img.size,
                    'context': context or 'Screenshot for AI analysis',
                    'metadata': {
                        'original_size': img.size,
                        'processed_at': datetime.now().isoformat(),
                        'file_path': image_path
                    }
                }
        except Exception as e:
            return {'error': f'Failed to process screenshot: {str(e)}'}
    
    def create_visual_prompt(self, screenshot_data: Dict, question: str) -> str:
        """Create prompt that includes visual context"""
        return f"""
<visual_context>
    <screenshot>
        <description>{screenshot_data.get('context', 'Screenshot provided')}</description>
        <dimensions>{screenshot_data.get('dimensions', 'Unknown')}</dimensions>
        <image_data>{screenshot_data.get('data', '')}</image_data>
    </screenshot>
</visual_context>

<user_request>
{question}
</user_request>

Please analyze the provided screenshot and answer the question with specific reference to what you can see in the image.
"""
```

### Smart Screenshot Context

```python
class SmartScreenshotContext:
    def __init__(self):
        self.context_patterns = {
            'ui_error': ['error', 'exception', 'failed', 'warning'],
            'code_editor': ['def ', 'class ', 'import ', 'function'],
            'terminal': ['$', '>', 'npm', 'git', 'python'],
            'browser_dev': ['console', 'network', 'elements', 'sources'],
            'design_tool': ['layers', 'artboard', 'components', 'styles']
        }
    
    def detect_screenshot_type(self, text_from_ocr: str) -> str:
        """Detect what kind of screenshot this is"""
        text_lower = text_from_ocr.lower()
        
        scores = {}
        for context_type, keywords in self.context_patterns.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            scores[context_type] = score
        
        return max(scores, key=scores.get) if scores else 'general'
    
    def generate_context_aware_prompt(self, screenshot_type: str, 
                                    user_question: str) -> str:
        """Generate prompts optimized for screenshot type"""
        
        prompts = {
            'ui_error': """
Analyze this error screenshot with focus on:
1. Error message details and stack traces
2. UI state when error occurred  
3. Potential causes based on visible context
4. Specific steps to reproduce or fix
""",
            'code_editor': """
Review this code screenshot focusing on:
1. Code structure and syntax
2. Potential bugs or improvements
3. Best practices adherence
4. Context around the highlighted section
""",
            'terminal': """
Analyze this terminal screenshot for:
1. Command being executed
2. Output or error messages
3. Directory context and file structure
4. Next recommended actions
""",
            'browser_dev': """
Examine this browser dev tools screenshot for:
1. Console errors or warnings
2. Network issues or failed requests  
3. Element structure or CSS problems
4. JavaScript execution context
"""
        }
        
        base_prompt = prompts.get(screenshot_type, "Analyze this screenshot and provide insights based on what you observe.")
        
        return f"{base_prompt}\n\nUser Question: {user_question}"
```

## 📄 Document Processing Pipeline

Transform any document into structured, searchable context for AI consumption.

### Multi-Format Document Processor

```python
import PyPDF2
import docx
import markdown
from pathlib import Path

class DocumentProcessor:
    def __init__(self):
        self.processors = {
            '.pdf': self._process_pdf,
            '.docx': self._process_docx,
            '.doc': self._process_docx,
            '.txt': self._process_text,
            '.md': self._process_markdown,
            '.py': self._process_code,
            '.js': self._process_code,
            '.html': self._process_html,
            '.json': self._process_json
        }
    
    def process_document(self, file_path: str, 
                        chunk_size: int = 1000) -> List[Dict]:
        """Process document into structured chunks"""
        path = Path(file_path)
        
        if path.suffix.lower() not in self.processors:
            return [{'error': f'Unsupported file type: {path.suffix}'}]
        
        try:
            processor = self.processors[path.suffix.lower()]
            content = processor(str(path))
            
            # Split into manageable chunks
            chunks = self._chunk_content(content, chunk_size)
            
            return [{
                'chunk_id': i,
                'content': chunk,
                'source_file': path.name,
                'file_type': path.suffix,
                'processed_at': datetime.now().isoformat(),
                'word_count': len(chunk.split()),
                'metadata': {
                    'total_chunks': len(chunks),
                    'original_length': len(content)
                }
            } for i, chunk in enumerate(chunks)]
            
        except Exception as e:
            return [{'error': f'Failed to process {path.name}: {str(e)}'}]
    
    def _process_pdf(self, file_path: str) -> str:
        """Extract text from PDF"""
        text = ""
        with open(file_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                text += page.extract_text() + "\n"
        return text
    
    def _process_docx(self, file_path: str) -> str:
        """Extract text from Word document"""
        doc = docx.Document(file_path)
        return "\n".join([paragraph.text for paragraph in doc.paragraphs])
    
    def _process_text(self, file_path: str) -> str:
        """Process plain text file"""
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    
    def _process_markdown(self, file_path: str) -> str:
        """Process markdown with structure preservation"""
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        # Keep markdown structure for better context
        return content
    
    def _process_code(self, file_path: str) -> str:
        """Process code files with syntax awareness"""
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Add code context markers
        language = Path(file_path).suffix[1:]  # Remove the dot
        return f"```{language}\n{content}\n```"
    
    def _chunk_content(self, content: str, chunk_size: int) -> List[str]:
        """Intelligently chunk content preserving context"""
        if len(content) <= chunk_size:
            return [content]
        
        # Try to split on paragraph boundaries first
        paragraphs = content.split('\n\n')
        chunks = []
        current_chunk = ""
        
        for paragraph in paragraphs:
            if len(current_chunk) + len(paragraph) <= chunk_size:
                current_chunk += paragraph + "\n\n"
            else:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = paragraph + "\n\n"
        
        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks
```

## 🔍 RAG (Retrieval Augmented Generation)

RAG systems connect AI to your specific knowledge base, providing relevant context dynamically.

### Vector Database Implementation

```python
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
import pickle
from typing import List, Dict, Tuple

class RAGSystem:
    def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
        """Initialize RAG system with sentence transformer model"""
        self.model = SentenceTransformer(model_name)
        self.vector_store = None
        self.documents = []
        self.document_metadata = []
        
    def build_knowledge_base(self, documents: List[Dict]):
        """Build vector database from processed documents"""
        print(f"Building knowledge base from {len(documents)} documents...")
        
        # Extract text content
        texts = [doc['content'] for doc in documents]
        
        # Generate embeddings
        embeddings = self.model.encode(texts, show_progress_bar=True)
        
        # Initialize FAISS index
        dimension = embeddings.shape[1]
        self.vector_store = faiss.IndexFlatIP(dimension)  # Inner Product for similarity
        
        # Normalize embeddings for cosine similarity
        faiss.normalize_L2(embeddings)
        
        # Add to index
        self.vector_store.add(embeddings.astype('float32'))
        
        # Store documents and metadata
        self.documents = texts
        self.document_metadata = documents
        
        print(f"Knowledge base built with {self.vector_store.ntotal} embeddings")
    
    def retrieve_relevant_context(self, query: str, k: int = 5, 
                                min_similarity: float = 0.3) -> List[Dict]:
        """Retrieve most relevant documents for query"""
        if not self.vector_store:
            return []
        
        # Encode query
        query_embedding = self.model.encode([query])
        faiss.normalize_L2(query_embedding)
        
        # Search for similar documents
        similarities, indices = self.vector_store.search(
            query_embedding.astype('float32'), k
        )
        
        # Filter by minimum similarity and return results
        results = []
        for i, (similarity, idx) in enumerate(zip(similarities[0], indices[0])):
            if similarity >= min_similarity:
                results.append({
                    'content': self.documents[idx],
                    'metadata': self.document_metadata[idx],
                    'similarity_score': float(similarity),
                    'rank': i + 1
                })
        
        return results
    
    def create_rag_context(self, query: str, max_context_length: int = 4000) -> str:
        """Create contextual prompt with retrieved information"""
        relevant_docs = self.retrieve_relevant_context(query)
        
        if not relevant_docs:
            return f"<context>No relevant context found</context>\n<query>{query}</query>"
        
        context_parts = []
        current_length = 0
        
        for doc in relevant_docs:
            content = doc['content']
            metadata = doc['metadata']
            
            # Create context entry
            context_entry = f"""
<context_item similarity="{doc['similarity_score']:.3f}">
    <source>{metadata.get('source_file', 'Unknown')}</source>
    <content>{content}</content>
</context_item>"""
            
            if current_length + len(context_entry) > max_context_length:
                break
                
            context_parts.append(context_entry)
            current_length += len(context_entry)
        
        context_xml = f"""
<retrieved_context>
    {''.join(context_parts)}
</retrieved_context>

<user_query>{query}</user_query>

Please answer the query using the provided context. Reference specific sources when possible."""
        
        return context_xml
    
    def save_knowledge_base(self, file_path: str):
        """Save the knowledge base for later use"""
        data = {
            'documents': self.documents,
            'document_metadata': self.document_metadata,
            'model_name': self.model.get_sentence_embedding_dimension()
        }
        
        with open(file_path + '.pkl', 'wb') as f:
            pickle.dump(data, f)
        
        faiss.write_index(self.vector_store, file_path + '.faiss')
        print(f"Knowledge base saved to {file_path}")
    
    def load_knowledge_base(self, file_path: str):
        """Load previously saved knowledge base"""
        with open(file_path + '.pkl', 'rb') as f:
            data = pickle.load(f)
        
        self.documents = data['documents']
        self.document_metadata = data['document_metadata']
        self.vector_store = faiss.read_index(file_path + '.faiss')
        
        print(f"Knowledge base loaded with {len(self.documents)} documents")
```

### Complete RAG Integration

```python
class IntegratedFileContextSystem:
    def __init__(self, storage_path: str = "./knowledge_base"):
        self.document_processor = DocumentProcessor()
        self.rag_system = RAGSystem()
        self.screenshot_processor = ScreenshotProcessor()
        self.storage_path = storage_path
        
        # Ensure storage directory exists
        Path(storage_path).mkdir(exist_ok=True)
    
    def ingest_file(self, file_path: str, category: str = 'general') -> bool:
        """Ingest any file type into the knowledge base"""
        path = Path(file_path)
        
        try:
            if path.suffix.lower() in {'.png', '.jpg', '.jpeg', '.gif'}:
                # Process as screenshot
                screenshot_data = self.screenshot_processor.process_screenshot(file_path)
                # Convert to document format for RAG
                processed_docs = [{
                    'content': f"Screenshot: {screenshot_data.get('context', '')} [Visual content]",
                    'source_file': path.name,
                    'file_type': 'image',
                    'category': category,
                    'metadata': screenshot_data.get('metadata', {})
                }]
            else:
                # Process as document
                processed_docs = self.document_processor.process_document(file_path)
                for doc in processed_docs:
                    doc['category'] = category
            
            # Add to RAG system
            if not hasattr(self, '_accumulated_docs'):
                self._accumulated_docs = []
            
            self._accumulated_docs.extend(processed_docs)
            
            # Rebuild knowledge base if we have enough new content
            if len(self._accumulated_docs) >= 10:
                self._rebuild_knowledge_base()
            
            return True
            
        except Exception as e:
            print(f"Failed to ingest {file_path}: {e}")
            return False
    
    def query_with_context(self, query: str, include_visual: bool = True) -> str:
        """Query with full file context integration"""
        if not self.rag_system.vector_store:
            return f"<context>No knowledge base available</context>\n<query>{query}</query>"
        
        # Get RAG context
        context = self.rag_system.create_rag_context(query)
        
        return context
    
    def ingest_directory(self, directory_path: str, 
                        file_patterns: List[str] = None):
        """Ingest entire directory of files"""
        path = Path(directory_path)
        
        if not path.exists():
            print(f"Directory {directory_path} does not exist")
            return
        
        patterns = file_patterns or ['*.md', '*.txt', '*.pdf', '*.docx', 
                                    '*.py', '*.js', '*.html', '*.png', '*.jpg']
        
        files_processed = 0
        for pattern in patterns:
            for file_path in path.rglob(pattern):
                if self.ingest_file(str(file_path)):
                    files_processed += 1
        
        print(f"Processed {files_processed} files from {directory_path}")
        self._rebuild_knowledge_base()
    
    def _rebuild_knowledge_base(self):
        """Rebuild the RAG knowledge base with accumulated documents"""
        if hasattr(self, '_accumulated_docs') and self._accumulated_docs:
            self.rag_system.build_knowledge_base(self._accumulated_docs)
            
            # Save updated knowledge base
            kb_path = Path(self.storage_path) / "knowledge_base"
            self.rag_system.save_knowledge_base(str(kb_path))
            
            # Clear accumulated docs
            self._accumulated_docs = []
```

## 🎯 File Context Best Practices

### 1. **Optimize File Processing**
```python
# Good: Process files in batches
def batch_process_files(file_paths: List[str], batch_size: int = 10):
    for i in range(0, len(file_paths), batch_size):
        batch = file_paths[i:i + batch_size]
        process_batch(batch)
        update_vector_store()
        
# Bad: Process files one by one with full rebuild
def process_files_individually(file_paths: List[str]):
    for file_path in file_paths:
        process_file(file_path)
        rebuild_entire_knowledge_base()  # Expensive!
```

### 2. **Smart Context Selection**
```python
def select_optimal_context(query: str, available_context: List[Dict], 
                          max_tokens: int = 4000) -> List[Dict]:
    """Select best context within token budget"""
    # Score by relevance and freshness
    scored_context = []
    for item in available_context:
        relevance_score = item['similarity_score']
        freshness_score = calculate_freshness(item['metadata']['processed_at'])
        
        combined_score = relevance_score * 0.7 + freshness_score * 0.3
        scored_context.append((combined_score, item))
    
    # Sort by score and select within token budget
    scored_context.sort(reverse=True)
    
    selected = []
    total_tokens = 0
    
    for score, item in scored_context:
        item_tokens = estimate_tokens(item['content'])
        if total_tokens + item_tokens <= max_tokens:
            selected.append(item)
            total_tokens += item_tokens
        else:
            break
    
    return selected
```

### 3. **Visual Context Guidelines**

**✅ Effective Screenshot Usage:**
- Include error messages with full stack traces
- Show UI state when problems occur  
- Capture relevant surrounding context
- Add descriptive context about what you're trying to achieve

**❌ Avoid These Mistakes:**
- Screenshots too small to read text clearly
- Missing relevant parts of the interface
- No context about what the problem is
- Screenshots of code instead of sharing actual code files

### 4. **Document Chunking Strategy**

```python
def intelligent_chunking(content: str, max_chunk_size: int = 1000) -> List[str]:
    """Chunk documents while preserving semantic boundaries"""
    
    # Try different splitting strategies in order of preference
    splitting_strategies = [
        ('\n\n## ', '## '),  # Markdown sections
        ('\n\n# ', '# '),    # Markdown chapters  
        ('\n\n', ''),       # Paragraphs
        ('\n', ''),         # Lines
        ('. ', '. ')        # Sentences
    ]
    
    for separator, prefix in splitting_strategies:
        if separator in content:
            chunks = []
            parts = content.split(separator)
            
            current_chunk = parts[0]
            for part in parts[1:]:
                test_chunk = current_chunk + separator + prefix + part
                
                if len(test_chunk) <= max_chunk_size:
                    current_chunk = test_chunk
                else:
                    chunks.append(current_chunk)
                    current_chunk = prefix + part
            
            if current_chunk:
                chunks.append(current_chunk)
            
            return chunks
    
    # Fallback to simple character chunking
    return [content[i:i+max_chunk_size] 
            for i in range(0, len(content), max_chunk_size)]
```

## 📊 Performance Monitoring

Track your file context system effectiveness:

```python
class FileContextMetrics:
    def __init__(self):
        self.metrics = {
            'retrieval_times': [],
            'context_relevance_scores': [],
            'token_usage': [],
            'user_satisfaction_ratings': []
        }
    
    def record_retrieval(self, query: str, results: List[Dict], 
                        retrieval_time: float, user_rating: int = None):
        """Record metrics for analysis"""
        self.metrics['retrieval_times'].append(retrieval_time)
        
        if results:
            avg_relevance = sum(r['similarity_score'] for r in results) / len(results)
            self.metrics['context_relevance_scores'].append(avg_relevance)
            
            total_tokens = sum(estimate_tokens(r['content']) for r in results)
            self.metrics['token_usage'].append(total_tokens)
        
        if user_rating:
            self.metrics['user_satisfaction_ratings'].append(user_rating)
    
    def get_performance_report(self) -> Dict:
        """Generate performance analysis report"""
        return {
            'avg_retrieval_time': np.mean(self.metrics['retrieval_times']),
            'avg_relevance_score': np.mean(self.metrics['context_relevance_scores']),
            'avg_tokens_per_query': np.mean(self.metrics['token_usage']),
            'user_satisfaction': np.mean(self.metrics['user_satisfaction_ratings']),
            'total_queries': len(self.metrics['retrieval_times'])
        }
```

## 🚀 Implementation Roadmap

### Week 1: Basic File Processing
- Implement document processor for common file types
- Build simple screenshot integration
- Create file ingestion pipeline

### Week 2: RAG System
- Set up vector database (FAISS or Pinecone)
- Implement semantic search
- Build context retrieval system

### Week 3: Integration & Optimization  
- Combine with memory systems from previous chapter
- Optimize for token efficiency
- Add performance monitoring

### Week 4: Advanced Features
- Smart context selection algorithms
- Visual context analysis improvements  
- Production deployment optimization

## 🎯 What's Next?

You now have rich file context feeding into your AI interactions. Next, learn how to give AI access to tools and actions:

**[Tool Selection Strategy →](04_Tool_Selection_Strategy.md)**

Discover how AI chooses tools, master 10 essential MCP connectors, and build sophisticated tool orchestration systems.

---

**Remember**: The goal isn't to dump all your files into AI context—it's to provide exactly the right information at exactly the right moment.