# Memory Systems

*Implementing persistent context storage and intelligent retrieval*

## 🧠 Types of Memory in AI Systems

AI memory isn't just about storing data—it's about storing the *right* data in the *right* way for *efficient* retrieval. There are three essential types of memory you need to manage:

### 1. 💬 Session Memory (Short-term)
**What it stores**: Current conversation context, immediate working memory  
**Lifespan**: Single interaction session  
**Storage**: In-memory, temporary files  
**Use case**: Maintaining context within a single work session  

### 2. 👤 Personal Memory (Long-term)
**What it stores**: User preferences, coding style, skill level, past decisions  
**Lifespan**: Persistent across all sessions  
**Storage**: Local database, user profiles  
**Use case**: Personalizing AI behavior and maintaining relationships  

### 3. 📚 Knowledge Memory (Domain-specific)
**What it stores**: Project context, technical documentation, domain expertise  
**Lifespan**: Project or domain-specific persistence  
**Storage**: Vector databases, structured knowledge graphs  
**Use case**: Providing relevant context for specific projects or domains  

## 🗄️ Storage Architecture

### Simple In-Memory Storage (Quick Start)

For immediate context within a session:

```python
class SessionMemory:
    def __init__(self):
        self.conversation_history = []
        self.user_preferences = {}
        self.working_context = {}
        
    def add_interaction(self, user_input, ai_response, metadata=None):
        self.conversation_history.append({
            'timestamp': datetime.now().isoformat(),
            'user_input': user_input,
            'ai_response': ai_response,
            'metadata': metadata or {}
        })
        
    def get_recent_context(self, turns=5):
        return self.conversation_history[-turns:]
        
    def summarize_session(self):
        # Compress long conversations into key points
        if len(self.conversation_history) > 10:
            return self._extract_key_points(self.conversation_history)
        return self.conversation_history
```

### MySQL Local Storage (Production Ready)

For persistent memory across sessions:

```sql
-- Database Schema
CREATE DATABASE ai_context;

CREATE TABLE user_profiles (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id VARCHAR(50) UNIQUE,
    name VARCHAR(100),
    expertise_level ENUM('beginner', 'intermediate', 'advanced', 'expert'),
    preferred_languages JSON,
    coding_style_preferences JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE conversation_sessions (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id VARCHAR(50),
    session_id VARCHAR(100),
    project_context VARCHAR(200),
    started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_activity TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    session_summary TEXT,
    INDEX idx_user_id (user_id),
    INDEX idx_session_id (session_id)
);

CREATE TABLE conversation_turns (
    id INT PRIMARY KEY AUTO_INCREMENT,
    session_id VARCHAR(100),
    turn_number INT,
    user_input TEXT,
    ai_response TEXT,
    context_used JSON,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_session_id (session_id)
);

CREATE TABLE knowledge_base (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id VARCHAR(50),
    category VARCHAR(100),
    title VARCHAR(200),
    content TEXT,
    embedding VECTOR(1536), -- For semantic search
    relevance_score FLOAT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_user_category (user_id, category),
    INDEX idx_embedding (embedding)
);
```

### Python Implementation

```python
import mysql.connector
import json
from datetime import datetime
from typing import Dict, List, Any, Optional

class AIMemoryManager:
    def __init__(self, db_config: Dict[str, str]):
        self.db = mysql.connector.connect(**db_config)
        self.cursor = self.db.cursor(dictionary=True)
        
    def store_user_profile(self, user_id: str, profile_data: Dict):
        """Store or update user profile information"""
        query = """
        INSERT INTO user_profiles (user_id, name, expertise_level, 
                                 preferred_languages, coding_style_preferences)
        VALUES (%s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            name = VALUES(name),
            expertise_level = VALUES(expertise_level),
            preferred_languages = VALUES(preferred_languages),
            coding_style_preferences = VALUES(coding_style_preferences),
            updated_at = CURRENT_TIMESTAMP
        """
        
        values = (
            user_id,
            profile_data.get('name'),
            profile_data.get('expertise_level', 'intermediate'),
            json.dumps(profile_data.get('preferred_languages', [])),
            json.dumps(profile_data.get('coding_style', {}))
        )
        
        self.cursor.execute(query, values)
        self.db.commit()
        
    def get_user_profile(self, user_id: str) -> Optional[Dict]:
        """Retrieve user profile for context"""
        query = "SELECT * FROM user_profiles WHERE user_id = %s"
        self.cursor.execute(query, (user_id,))
        result = self.cursor.fetchone()
        
        if result:
            # Parse JSON fields
            result['preferred_languages'] = json.loads(result['preferred_languages'])
            result['coding_style_preferences'] = json.loads(result['coding_style_preferences'])
            
        return result
        
    def store_conversation_turn(self, session_id: str, turn_number: int,
                              user_input: str, ai_response: str, 
                              context_used: Dict = None):
        """Store individual conversation turn"""
        query = """
        INSERT INTO conversation_turns 
        (session_id, turn_number, user_input, ai_response, context_used)
        VALUES (%s, %s, %s, %s, %s)
        """
        
        values = (
            session_id,
            turn_number,
            user_input,
            ai_response,
            json.dumps(context_used or {})
        )
        
        self.cursor.execute(query, values)
        self.db.commit()
        
    def get_relevant_context(self, user_id: str, query_text: str, 
                           limit: int = 5) -> List[Dict]:
        """Retrieve most relevant context for current query"""
        # Simple keyword-based relevance (in production, use vector similarity)
        search_query = """
        SELECT kb.title, kb.content, kb.relevance_score,
               ct.user_input, ct.ai_response, ct.timestamp
        FROM knowledge_base kb
        LEFT JOIN conversation_turns ct ON kb.user_id = %s
        WHERE kb.user_id = %s 
        AND (kb.content LIKE %s OR ct.user_input LIKE %s)
        ORDER BY kb.relevance_score DESC, ct.timestamp DESC
        LIMIT %s
        """
        
        search_term = f"%{query_text}%"
        self.cursor.execute(search_query, (user_id, user_id, search_term, search_term, limit))
        
        return self.cursor.fetchall()
```

## 🗜️ Context Compression Strategies

Memory systems need intelligent compression to avoid token limit issues:

### 1. **Sliding Window with Summarization**

```python
class ContextCompressor:
    def __init__(self, max_turns: int = 20, compression_ratio: float = 0.3):
        self.max_turns = max_turns
        self.compression_ratio = compression_ratio
        
    def compress_conversation(self, conversation_history: List[Dict]) -> List[Dict]:
        """Compress old conversation while preserving recent context"""
        if len(conversation_history) <= self.max_turns:
            return conversation_history
            
        # Keep recent turns as-is
        recent_turns = conversation_history[-self.max_turns//2:]
        
        # Compress older turns
        old_turns = conversation_history[:-self.max_turns//2]
        compressed_old = self._summarize_turns(old_turns)
        
        return compressed_old + recent_turns
        
    def _summarize_turns(self, turns: List[Dict]) -> List[Dict]:
        """Summarize multiple turns into key points"""
        # Group related turns
        topics = self._group_by_topic(turns)
        
        summaries = []
        for topic, topic_turns in topics.items():
            key_points = self._extract_key_points(topic_turns)
            summaries.append({
                'type': 'summary',
                'topic': topic,
                'key_points': key_points,
                'original_turn_count': len(topic_turns),
                'timestamp': topic_turns[-1]['timestamp']
            })
            
        return summaries
```

### 2. **Semantic Chunking**

```python
def chunk_by_semantic_similarity(conversation: List[Dict], 
                                threshold: float = 0.7) -> List[List[Dict]]:
    """Group conversation turns by semantic similarity"""
    chunks = []
    current_chunk = [conversation[0]] if conversation else []
    
    for i in range(1, len(conversation)):
        similarity = calculate_similarity(
            current_chunk[-1]['user_input'],
            conversation[i]['user_input']
        )
        
        if similarity > threshold:
            current_chunk.append(conversation[i])
        else:
            if current_chunk:
                chunks.append(current_chunk)
            current_chunk = [conversation[i]]
            
    if current_chunk:
        chunks.append(current_chunk)
        
    return chunks

def calculate_similarity(text1: str, text2: str) -> float:
    """Simple similarity calculation (use sentence transformers in production)"""
    words1 = set(text1.lower().split())
    words2 = set(text2.lower().split())
    
    intersection = words1.intersection(words2)
    union = words1.union(words2)
    
    return len(intersection) / len(union) if union else 0
```

## 🎯 Smart Retrieval Strategies

### 1. **Relevance-Based Retrieval**

```python
class SmartRetrieval:
    def __init__(self, memory_manager: AIMemoryManager):
        self.memory = memory_manager
        
    def get_contextual_memory(self, user_id: str, current_query: str, 
                            session_context: Dict = None) -> Dict[str, Any]:
        """Retrieve most relevant memory for current context"""
        
        # Get user profile for personalization
        profile = self.memory.get_user_profile(user_id)
        
        # Get relevant conversation history
        relevant_history = self.memory.get_relevant_context(
            user_id, current_query, limit=5
        )
        
        # Get session-specific context
        session_memory = self._get_session_context(session_context)
        
        # Combine and rank by relevance
        context_package = {
            'user_profile': profile,
            'relevant_history': relevant_history,
            'session_context': session_memory,
            'retrieval_metadata': {
                'query': current_query,
                'timestamp': datetime.now().isoformat(),
                'relevance_scores': self._calculate_relevance_scores(
                    current_query, relevant_history
                )
            }
        }
        
        return context_package
        
    def _calculate_relevance_scores(self, query: str, 
                                  context_items: List[Dict]) -> List[float]:
        """Calculate relevance scores for context ranking"""
        scores = []
        query_words = set(query.lower().split())
        
        for item in context_items:
            content = item.get('content', '') + ' ' + item.get('user_input', '')
            content_words = set(content.lower().split())
            
            # Simple TF-IDF-like scoring
            common_words = query_words.intersection(content_words)
            score = len(common_words) / len(query_words) if query_words else 0
            
            # Boost recent items
            if item.get('timestamp'):
                recency_boost = self._calculate_recency_boost(item['timestamp'])
                score *= (1 + recency_boost)
                
            scores.append(score)
            
        return scores
```

### 2. **Contextual Memory Injection**

```python
def build_context_prompt(user_query: str, context_package: Dict) -> str:
    """Build a comprehensive context-aware prompt"""
    
    prompt_parts = []
    
    # User profile context
    if context_package.get('user_profile'):
        profile = context_package['user_profile']
        prompt_parts.append(f"""
<user_context>
    <expertise_level>{profile.get('expertise_level', 'intermediate')}</expertise_level>
    <preferred_languages>{', '.join(profile.get('preferred_languages', []))}</preferred_languages>
    <coding_style>{json.dumps(profile.get('coding_style_preferences', {}))}</coding_style>
</user_context>""")
    
    # Relevant conversation history
    if context_package.get('relevant_history'):
        history_items = []
        for item in context_package['relevant_history'][:3]:  # Top 3 most relevant
            history_items.append(f"""
    <previous_interaction>
        <context>{item.get('title', 'Previous conversation')}</context>
        <user_query>{item.get('user_input', '')}</user_query>
        <ai_response_summary>{item.get('ai_response', '')[:200]}...</ai_response_summary>
    </previous_interaction>""")
            
        if history_items:
            prompt_parts.append(f"""
<conversation_history>
    {''.join(history_items)}
</conversation_history>""")
    
    # Current session context
    if context_package.get('session_context'):
        session = context_package['session_context']
        prompt_parts.append(f"""
<current_session>
    <working_on>{session.get('current_project', 'Unknown')}</working_on>
    <session_goals>{session.get('goals', 'General assistance')}</session_goals>
</current_session>""")
    
    # The actual user query
    prompt_parts.append(f"""
<current_request>
{user_query}
</current_request>""")
    
    return '\n'.join(prompt_parts)
```

## 📊 Performance Considerations

### Memory System Metrics

Track these key performance indicators:

```python
class MemoryMetrics:
    def __init__(self):
        self.metrics = {
            'context_retrieval_time': [],
            'relevance_scores': [],
            'token_usage': [],
            'user_satisfaction': []
        }
        
    def record_retrieval_performance(self, retrieval_time: float, 
                                   relevance_score: float, 
                                   token_count: int):
        self.metrics['context_retrieval_time'].append(retrieval_time)
        self.metrics['relevance_scores'].append(relevance_score)
        self.metrics['token_usage'].append(token_count)
        
    def get_performance_summary(self) -> Dict:
        return {
            'avg_retrieval_time': sum(self.metrics['context_retrieval_time']) / 
                                len(self.metrics['context_retrieval_time']),
            'avg_relevance': sum(self.metrics['relevance_scores']) / 
                           len(self.metrics['relevance_scores']),
            'avg_token_usage': sum(self.metrics['token_usage']) / 
                             len(self.metrics['token_usage']),
            'total_interactions': len(self.metrics['context_retrieval_time'])
        }
```

## 🎯 Best Practices

### 1. **Start Simple, Scale Gradually**
- Begin with in-memory session storage
- Add MySQL persistence when you need cross-session memory
- Implement vector search when you have large knowledge bases

### 2. **Optimize for Relevance, Not Volume**
- Better to have 3 highly relevant context items than 10 mediocre ones
- Measure and improve relevance scoring continuously
- User feedback is crucial for tuning retrieval

### 3. **Balance Freshness and History**
- Recent context usually more relevant than old
- But don't ignore valuable historical insights
- Use time-decay functions for relevance scoring

### 4. **Monitor Token Usage**
- Context can quickly consume token budgets
- Implement compression strategies early
- Track token costs per interaction

## ⚡ Quick Implementation Guide

Ready to implement your own memory system? Follow this progression:

1. **Week 1**: Implement basic session memory with in-memory storage
2. **Week 2**: Add MySQL persistence for user profiles and conversation history  
3. **Week 3**: Build context compression and smart retrieval
4. **Week 4**: Add performance monitoring and optimization

## 🚀 What's Next?

Now that you understand memory systems, you're ready to learn about integrating files and documents:

**[File Context Integration →](03_File_Context_Integration.md)**

Learn how to incorporate screenshots, documents, and implement RAG (Retrieval Augmented Generation) for even richer context.

---

**Remember**: Great memory systems are like great assistants—they remember what matters, forget what doesn't, and always provide exactly what you need when you need it.