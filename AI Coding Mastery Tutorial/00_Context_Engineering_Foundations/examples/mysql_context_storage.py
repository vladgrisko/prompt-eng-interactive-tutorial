"""
MySQL Context Storage Implementation
Complete working example for persistent AI memory systems
"""

import mysql.connector
import json
import hashlib
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
from dataclasses import dataclass

@dataclass
class ContextItem:
    content: str
    category: str
    relevance_score: float
    timestamp: datetime
    metadata: Dict[str, Any]

class AIMemoryManager:
    def __init__(self, db_config: Dict[str, str]):
        """
        Initialize connection to MySQL database
        
        db_config example:
        {
            'host': 'localhost',
            'user': 'ai_user',
            'password': 'your_password',
            'database': 'ai_context'
        }
        """
        self.db = mysql.connector.connect(**db_config)
        self.cursor = self.db.cursor(dictionary=True)
        self.setup_database()
        
    def setup_database(self):
        """Create necessary tables if they don't exist"""
        tables = {
            'user_profiles': """
                CREATE TABLE IF NOT EXISTS user_profiles (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    user_id VARCHAR(50) UNIQUE,
                    name VARCHAR(100),
                    expertise_level ENUM('beginner', 'intermediate', 'advanced', 'expert') DEFAULT 'intermediate',
                    preferred_languages JSON,
                    coding_style_preferences JSON,
                    project_context JSON,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
                )
            """,
            'conversation_sessions': """
                CREATE TABLE IF NOT EXISTS conversation_sessions (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    user_id VARCHAR(50),
                    session_id VARCHAR(100),
                    project_name VARCHAR(200),
                    session_summary TEXT,
                    started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_activity TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    INDEX idx_user_id (user_id),
                    INDEX idx_session_id (session_id)
                )
            """,
            'conversation_turns': """
                CREATE TABLE IF NOT EXISTS conversation_turns (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    session_id VARCHAR(100),
                    turn_number INT,
                    user_input TEXT,
                    ai_response TEXT,
                    context_used JSON,
                    success_rating FLOAT DEFAULT 0,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    INDEX idx_session_id (session_id),
                    INDEX idx_timestamp (timestamp)
                )
            """,
            'knowledge_base': """
                CREATE TABLE IF NOT EXISTS knowledge_base (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    user_id VARCHAR(50),
                    category VARCHAR(100),
                    title VARCHAR(200),
                    content TEXT,
                    content_hash VARCHAR(64),
                    relevance_score FLOAT DEFAULT 0,
                    usage_count INT DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    INDEX idx_user_category (user_id, category),
                    INDEX idx_content_hash (content_hash),
                    INDEX idx_relevance (relevance_score DESC)
                )
            """
        }
        
        for table_name, create_sql in tables.items():
            try:
                self.cursor.execute(create_sql)
                self.db.commit()
            except mysql.connector.Error as e:
                print(f"Error creating table {table_name}: {e}")
    
    def store_user_profile(self, user_id: str, profile_data: Dict):
        """Store or update comprehensive user profile"""
        query = """
        INSERT INTO user_profiles 
        (user_id, name, expertise_level, preferred_languages, 
         coding_style_preferences, project_context)
        VALUES (%s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            name = VALUES(name),
            expertise_level = VALUES(expertise_level),
            preferred_languages = VALUES(preferred_languages),
            coding_style_preferences = VALUES(coding_style_preferences),
            project_context = VALUES(project_context),
            updated_at = CURRENT_TIMESTAMP
        """
        
        values = (
            user_id,
            profile_data.get('name', 'Unknown User'),
            profile_data.get('expertise_level', 'intermediate'),
            json.dumps(profile_data.get('preferred_languages', [])),
            json.dumps(profile_data.get('coding_style', {})),
            json.dumps(profile_data.get('project_context', {}))
        )
        
        try:
            self.cursor.execute(query, values)
            self.db.commit()
            return True
        except mysql.connector.Error as e:
            print(f"Error storing user profile: {e}")
            return False
    
    def get_user_profile(self, user_id: str) -> Optional[Dict]:
        """Retrieve complete user profile for context"""
        query = """
        SELECT user_id, name, expertise_level, preferred_languages,
               coding_style_preferences, project_context, 
               created_at, updated_at
        FROM user_profiles 
        WHERE user_id = %s
        """
        
        try:
            self.cursor.execute(query, (user_id,))
            result = self.cursor.fetchone()
            
            if result:
                # Parse JSON fields
                result['preferred_languages'] = json.loads(result['preferred_languages'] or '[]')
                result['coding_style_preferences'] = json.loads(result['coding_style_preferences'] or '{}')
                result['project_context'] = json.loads(result['project_context'] or '{}')
                
            return result
        except mysql.connector.Error as e:
            print(f"Error retrieving user profile: {e}")
            return None
    
    def start_conversation_session(self, user_id: str, project_name: str = None) -> str:
        """Start new conversation session and return session ID"""
        session_id = f"{user_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        query = """
        INSERT INTO conversation_sessions (user_id, session_id, project_name)
        VALUES (%s, %s, %s)
        """
        
        try:
            self.cursor.execute(query, (user_id, session_id, project_name))
            self.db.commit()
            return session_id
        except mysql.connector.Error as e:
            print(f"Error starting session: {e}")
            return None
    
    def store_conversation_turn(self, session_id: str, turn_number: int,
                              user_input: str, ai_response: str, 
                              context_used: Dict = None,
                              success_rating: float = None):
        """Store individual conversation turn with context tracking"""
        query = """
        INSERT INTO conversation_turns 
        (session_id, turn_number, user_input, ai_response, context_used, success_rating)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        
        values = (
            session_id,
            turn_number,
            user_input,
            ai_response,
            json.dumps(context_used or {}),
            success_rating
        )
        
        try:
            self.cursor.execute(query, values)
            self.db.commit()
            
            # Update session last activity
            self._update_session_activity(session_id)
            return True
        except mysql.connector.Error as e:
            print(f"Error storing conversation turn: {e}")
            return False
    
    def add_knowledge_item(self, user_id: str, category: str, title: str, 
                          content: str, relevance_score: float = 0.5):
        """Add item to knowledge base with deduplication"""
        content_hash = hashlib.sha256(content.encode()).hexdigest()
        
        # Check if content already exists
        check_query = """
        SELECT id FROM knowledge_base 
        WHERE user_id = %s AND content_hash = %s
        """
        
        self.cursor.execute(check_query, (user_id, content_hash))
        if self.cursor.fetchone():
            return False  # Content already exists
        
        query = """
        INSERT INTO knowledge_base 
        (user_id, category, title, content, content_hash, relevance_score)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        
        try:
            self.cursor.execute(query, (user_id, category, title, content, 
                                      content_hash, relevance_score))
            self.db.commit()
            return True
        except mysql.connector.Error as e:
            print(f"Error adding knowledge item: {e}")
            return False
    
    def get_relevant_context(self, user_id: str, query_text: str, 
                           category: str = None, limit: int = 5) -> List[Dict]:
        """Retrieve most relevant context using keyword matching"""
        base_query = """
        SELECT kb.title, kb.content, kb.relevance_score, kb.usage_count,
               kb.category, kb.created_at,
               ct.user_input, ct.ai_response, ct.timestamp as conversation_time
        FROM knowledge_base kb
        LEFT JOIN conversation_turns ct ON MATCH(ct.user_input) AGAINST(%s IN NATURAL LANGUAGE MODE)
        WHERE kb.user_id = %s
        """
        
        params = [query_text, user_id]
        
        # Add content matching
        base_query += " AND MATCH(kb.content) AGAINST(%s IN NATURAL LANGUAGE MODE)"
        params.append(query_text)
        
        # Add category filter if specified
        if category:
            base_query += " AND kb.category = %s"
            params.append(category)
        
        # Order by relevance and usage
        base_query += """
        ORDER BY 
            (kb.relevance_score * 0.4 + 
             (kb.usage_count / 10.0) * 0.3 + 
             (CASE WHEN ct.timestamp IS NOT NULL THEN 0.3 ELSE 0 END)) DESC
        LIMIT %s
        """
        params.append(limit)
        
        try:
            self.cursor.execute(base_query, params)
            results = self.cursor.fetchall()
            
            # Update usage count for retrieved items
            for result in results:
                if result.get('title'):
                    self._increment_usage_count(user_id, result['title'])
            
            return results
        except mysql.connector.Error as e:
            print(f"Error retrieving relevant context: {e}")
            return []
    
    def get_session_summary(self, session_id: str) -> Dict:
        """Get comprehensive session summary with key insights"""
        session_query = """
        SELECT s.user_id, s.project_name, s.started_at, s.last_activity,
               COUNT(ct.id) as turn_count,
               AVG(ct.success_rating) as avg_success_rating
        FROM conversation_sessions s
        LEFT JOIN conversation_turns ct ON s.session_id = ct.session_id
        WHERE s.session_id = %s
        GROUP BY s.id
        """
        
        turns_query = """
        SELECT turn_number, user_input, ai_response, context_used, 
               success_rating, timestamp
        FROM conversation_turns
        WHERE session_id = %s
        ORDER BY turn_number
        """
        
        try:
            # Get session overview
            self.cursor.execute(session_query, (session_id,))
            session_data = self.cursor.fetchone()
            
            if not session_data:
                return {}
            
            # Get all turns
            self.cursor.execute(turns_query, (session_id,))
            turns = self.cursor.fetchall()
            
            return {
                'session_info': session_data,
                'turns': turns,
                'insights': self._analyze_session_patterns(turns)
            }
        except mysql.connector.Error as e:
            print(f"Error getting session summary: {e}")
            return {}
    
    def cleanup_old_data(self, days_to_keep: int = 30):
        """Clean up old conversation data to manage storage"""
        cutoff_date = datetime.now() - timedelta(days=days_to_keep)
        
        cleanup_queries = [
            ("conversation_turns", "timestamp < %s"),
            ("conversation_sessions", "last_activity < %s"),
            ("knowledge_base", "created_at < %s AND usage_count = 0")
        ]
        
        for table, condition in cleanup_queries:
            try:
                query = f"DELETE FROM {table} WHERE {condition}"
                self.cursor.execute(query, (cutoff_date,))
                deleted_rows = self.cursor.rowcount
                self.db.commit()
                print(f"Cleaned up {deleted_rows} old records from {table}")
            except mysql.connector.Error as e:
                print(f"Error cleaning up {table}: {e}")
    
    def _update_session_activity(self, session_id: str):
        """Update last activity timestamp for session"""
        query = """
        UPDATE conversation_sessions 
        SET last_activity = CURRENT_TIMESTAMP 
        WHERE session_id = %s
        """
        self.cursor.execute(query, (session_id,))
    
    def _increment_usage_count(self, user_id: str, title: str):
        """Increment usage count for knowledge base item"""
        query = """
        UPDATE knowledge_base 
        SET usage_count = usage_count + 1,
            relevance_score = LEAST(1.0, relevance_score + 0.01)
        WHERE user_id = %s AND title = %s
        """
        self.cursor.execute(query, (user_id, title))
    
    def _analyze_session_patterns(self, turns: List[Dict]) -> Dict:
        """Analyze conversation patterns for insights"""
        if not turns:
            return {}
        
        # Calculate basic metrics
        total_turns = len(turns)
        successful_turns = [t for t in turns if t.get('success_rating', 0) > 0.7]
        
        # Identify common topics
        all_inputs = ' '.join([t.get('user_input', '') for t in turns])
        common_words = self._extract_common_words(all_inputs)
        
        return {
            'total_turns': total_turns,
            'success_rate': len(successful_turns) / total_turns if total_turns > 0 else 0,
            'common_topics': common_words[:5],
            'session_duration': self._calculate_session_duration(turns),
            'context_usage_frequency': self._analyze_context_usage(turns)
        }
    
    def _extract_common_words(self, text: str, min_length: int = 4) -> List[str]:
        """Extract most common meaningful words from text"""
        import collections
        import re
        
        # Simple word extraction (in production, use proper NLP)
        words = re.findall(r'\b[a-zA-Z]{' + str(min_length) + ',}\b', text.lower())
        
        # Filter out common words
        stop_words = {'this', 'that', 'with', 'have', 'will', 'from', 'they', 'been', 'were', 'said'}
        words = [w for w in words if w not in stop_words]
        
        return [word for word, count in collections.Counter(words).most_common(10)]
    
    def _calculate_session_duration(self, turns: List[Dict]) -> Dict:
        """Calculate session duration metrics"""
        if len(turns) < 2:
            return {'duration_minutes': 0}
        
        first_turn = turns[0]['timestamp']
        last_turn = turns[-1]['timestamp']
        
        if isinstance(first_turn, str):
            first_turn = datetime.fromisoformat(first_turn)
        if isinstance(last_turn, str):
            last_turn = datetime.fromisoformat(last_turn)
        
        duration = last_turn - first_turn
        return {
            'duration_minutes': duration.total_seconds() / 60,
            'turns_per_minute': len(turns) / max(1, duration.total_seconds() / 60)
        }
    
    def _analyze_context_usage(self, turns: List[Dict]) -> Dict:
        """Analyze how context was used throughout the session"""
        context_usage = {'total_context_items': 0, 'context_categories': {}}
        
        for turn in turns:
            context_used = turn.get('context_used', {})
            if isinstance(context_used, str):
                try:
                    context_used = json.loads(context_used)
                except:
                    continue
            
            if isinstance(context_used, dict):
                for category, items in context_used.items():
                    if isinstance(items, list):
                        context_usage['total_context_items'] += len(items)
                        context_usage['context_categories'][category] = \
                            context_usage['context_categories'].get(category, 0) + len(items)
        
        return context_usage
    
    def close(self):
        """Close database connection"""
        if self.cursor:
            self.cursor.close()
        if self.db:
            self.db.close()

# Example usage and testing
if __name__ == "__main__":
    # Database configuration
    db_config = {
        'host': 'localhost',
        'user': 'root',  # Change to your MySQL user
        'password': 'password',  # Change to your MySQL password
        'database': 'ai_context'
    }
    
    # Initialize memory manager
    memory = AIMemoryManager(db_config)
    
    # Example user profile
    user_profile = {
        'name': 'John Developer',
        'expertise_level': 'advanced',
        'preferred_languages': ['Python', 'JavaScript', 'Go'],
        'coding_style': {
            'prefer_functional': True,
            'max_line_length': 120,
            'use_type_hints': True
        },
        'project_context': {
            'current_project': 'E-commerce API',
            'tech_stack': ['FastAPI', 'PostgreSQL', 'Redis']
        }
    }
    
    # Store user profile
    memory.store_user_profile('john_dev', user_profile)
    
    # Start conversation session
    session_id = memory.start_conversation_session('john_dev', 'E-commerce API')
    
    # Add some knowledge base items
    memory.add_knowledge_item(
        'john_dev',
        'best_practices',
        'API Error Handling',
        'Always use proper HTTP status codes and provide meaningful error messages in API responses',
        0.8
    )
    
    # Store conversation turns
    memory.store_conversation_turn(
        session_id,
        1,
        'How should I handle authentication in my FastAPI app?',
        'For FastAPI authentication, I recommend using JWT tokens with proper validation...',
        {'knowledge_base': ['API Error Handling'], 'user_profile': ['expertise_level', 'preferred_languages']},
        0.9
    )
    
    # Retrieve relevant context
    context = memory.get_relevant_context('john_dev', 'authentication security best practices')
    print("Relevant context:", json.dumps(context, indent=2, default=str))
    
    # Get session summary
    summary = memory.get_session_summary(session_id)
    print("Session summary:", json.dumps(summary, indent=2, default=str))
    
    # Clean up
    memory.close()