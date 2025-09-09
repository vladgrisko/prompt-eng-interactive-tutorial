# 05. Advanced Prompt Architecture: The 6-Part Control System

## Overview

The fourth and final pillar of context engineering is **Advanced Prompt Architecture** - your direct control interface for AI behavior. This isn't about writing better prompts; it's about architecting a system that gives you precise, predictable control over AI output.

## The Prompt Architecture Problem

Most developers treat prompts like casual conversation:
```
Bad Prompt: "Can you help me build a React component?"
```

Result: Unpredictable output, inconsistent quality, no control over format or constraints.

## The 6-Part Architecture

### 1. **Role**: Define the AI's Identity
```xml
<role>
You are a Senior Full-Stack Developer with 10+ years of experience in React, TypeScript, and enterprise-scale applications. You specialize in writing clean, maintainable, and well-tested code that follows industry best practices.
</role>
```

**Why Role Matters:**
- Sets expertise level and knowledge domain
- Influences writing style and technical depth
- Creates consistent personality across interactions

**Role Examples:**
```xml
<!-- For Code Reviews -->
<role>Senior Code Reviewer focused on security, performance, and maintainability</role>

<!-- For Architecture Design -->
<role>Solutions Architect specializing in scalable system design</role>

<!-- For DevOps Tasks -->
<role>Platform Engineer expert in containerization and CI/CD</role>
```

### 2. **Personality**: Control Response Style (Temperature)
```xml
<personality>
Temperature: 0.3 (focused and deterministic)
Style: Direct and technical, provide code examples with every explanation
Tone: Professional but approachable, use clear explanations without jargon
Approach: Start with the solution, then explain the reasoning
</personality>
```

**Temperature Guide:**
- **0.1-0.3**: Deterministic, consistent, perfect for code generation
- **0.4-0.6**: Balanced creativity and consistency, good for problem-solving
- **0.7-0.9**: Creative and exploratory, ideal for brainstorming

**Personality Components:**
```xml
<personality>
Temperature: 0.2
Verbosity: Concise - maximum 3 sentences per explanation
Code Style: Always include complete, runnable examples
Error Handling: Mention potential edge cases and solutions
Testing: Include basic test cases with each code solution
</personality>
```

### 3. **Request**: Specific Task Definition
```xml
<request>
Create a reusable React TypeScript component called `DataTable` that:
1. Accepts generic type T for row data
2. Implements sorting by column header clicks
3. Includes search functionality across all columns
4. Supports pagination with configurable page sizes
5. Handles loading and error states appropriately
</request>
```

**Request Best Practices:**
- Use numbered lists for multi-step tasks
- Include specific technical requirements
- Define success criteria clearly
- Mention integration constraints

**Request Templates:**
```xml
<!-- Code Generation -->
<request>
Build a [COMPONENT_TYPE] that [PRIMARY_FUNCTION] with the following requirements:
1. [REQUIREMENT_1]
2. [REQUIREMENT_2]  
3. [REQUIREMENT_3]
Integration: Must work with [EXISTING_SYSTEM]
Constraints: [TECHNICAL_LIMITS]
</request>

<!-- Bug Fix -->
<request>
Debug and fix the issue where [SPECIFIC_PROBLEM] occurs when [TRIGGER_CONDITIONS].
Expected Behavior: [CORRECT_BEHAVIOR]
Current Behavior: [INCORRECT_BEHAVIOR]
Environment: [TECH_STACK_DETAILS]
</request>
```

### 4. **Format**: Structure the Output
```xml
<format>
Provide response in this exact structure:
1. **Solution Overview** (2-3 sentences)
2. **Implementation** (complete TypeScript code)
3. **Usage Example** (integration example)
4. **Testing Approach** (test cases to verify functionality)
5. **Performance Notes** (optimization considerations)

Code blocks: Use TypeScript syntax highlighting
Comments: Include inline comments for complex logic
Imports: Show all required imports at the top
</format>
```

**Format Examples:**

**For Code Reviews:**
```xml
<format>
1. **Overall Assessment** (Pass/Fail with score 1-10)
2. **Critical Issues** (security, performance, bugs)
3. **Suggestions** (improvements and best practices)
4. **Detailed Comments** (line-by-line feedback)
5. **Action Items** (specific changes to make)
</format>
```

**For Architecture Design:**
```xml
<format>
1. **System Overview** (high-level architecture diagram in text)
2. **Core Components** (detailed component breakdown)
3. **Data Flow** (request/response patterns)
4. **Technology Stack** (specific tools and frameworks)
5. **Deployment Strategy** (infrastructure requirements)
6. **Scalability Plan** (growth considerations)
</format>
```

### 5. **Constraints**: Set Boundaries and Rules
```xml
<constraints>
Technical:
- Use TypeScript strict mode
- Maximum component complexity: 200 lines
- Must be compatible with React 18+
- No external dependencies beyond react and react-dom

Quality:
- Include PropTypes or TypeScript interfaces
- Add error boundaries for child components
- Implement proper keyboard navigation
- Follow WCAG 2.1 accessibility guidelines

Business:
- Component must render in under 16ms
- Memory usage under 10MB for 1000 rows
- Support IE11+ browser compatibility
</constraints>
```

**Constraint Categories:**

**Technical Constraints:**
```xml
<constraints>
- Framework: React 18 with TypeScript 5.0+
- Styling: CSS-in-JS using styled-components
- State Management: Context API only, no Redux
- Bundle Size: Component + dependencies < 50KB
- Performance: First Contentful Paint < 1.5s
</constraints>
```

**Security Constraints:**
```xml
<constraints>
- Input Validation: Sanitize all user inputs
- XSS Prevention: Use dangerouslySetInnerHTML only with DOMPurify
- CSRF Protection: Include CSRF tokens in all API calls
- Authentication: Check user permissions before rendering
- Data Exposure: No sensitive data in console.log statements
</constraints>
```

**Business Constraints:**
```xml
<constraints>
- Budget: Development time maximum 8 hours
- Timeline: Must be production-ready within 2 days
- Compatibility: Support mobile devices (iOS 12+, Android 9+)
- Localization: Support English, Spanish, French languages
- Compliance: Must meet SOX and GDPR requirements
</constraints>
```

### 6. **Evals**: Define Success Criteria
```xml
<evals>
Functional Tests:
- [ ] Component renders without errors
- [ ] Sorting works on all column types (string, number, date)
- [ ] Search filters results correctly
- [ ] Pagination displays correct page counts
- [ ] Loading state shows spinner
- [ ] Error state displays user-friendly message

Performance Tests:
- [ ] Renders 100 rows in < 100ms
- [ ] Memory usage stays under 5MB
- [ ] No memory leaks after unmount
- [ ] Bundle size under 25KB gzipped

Quality Tests:
- [ ] TypeScript compiles without warnings
- [ ] All unit tests pass (minimum 90% coverage)
- [ ] Accessibility score > 95 (Lighthouse)
- [ ] No console errors or warnings
</evals>
```

**Eval Templates:**

**Code Quality Evals:**
```xml
<evals>
Code Quality:
- [ ] ESLint passes with zero warnings
- [ ] Prettier formatting applied
- [ ] TypeScript strict mode compliance
- [ ] No unused imports or variables
- [ ] Function complexity < 10 (cyclomatic)

Testing:
- [ ] Unit test coverage > 90%
- [ ] Integration tests cover main user flows
- [ ] Error handling tests for edge cases
- [ ] Performance regression tests pass
</evals>
```

**Architecture Evals:**
```xml
<evals>
System Design:
- [ ] Handles 10,000 concurrent users
- [ ] 99.9% uptime SLA achievable
- [ ] Horizontal scaling strategy defined
- [ ] Database queries optimized (< 100ms average)
- [ ] API response times under 200ms

Security:
- [ ] Authentication/authorization implemented
- [ ] Data encryption at rest and in transit
- [ ] Input validation on all endpoints
- [ ] Security headers configured
- [ ] Penetration testing checklist complete
</evals>
```

## The Complete Architecture Template

```xml
<role>
Senior Full-Stack Developer with expertise in React, TypeScript, Node.js, and cloud architecture. Specialized in building scalable, maintainable enterprise applications.
</role>

<personality>
Temperature: 0.3
Style: Direct and practical, always include working code examples
Tone: Professional but friendly, explain complex concepts simply  
Approach: Solution-first, then explanation of reasoning
Code Quality: Production-ready code with proper error handling
</personality>

<request>
[Your specific request here - be detailed and precise]
</request>

<format>
1. **Solution Overview** (brief summary of approach)
2. **Implementation** (complete, runnable code)
3. **Integration Example** (how to use the solution)
4. **Testing Strategy** (unit and integration test approaches)
5. **Performance & Security Notes** (optimization and security considerations)

Code formatting: TypeScript with proper syntax highlighting
Comments: Inline comments for complex logic only
Imports: All required imports at the top of each file
</format>

<constraints>
Technical:
- Use TypeScript in strict mode
- Follow React best practices and hooks patterns
- Maximum function complexity: 15 lines
- Include proper error handling and loading states

Quality:
- Code must be production-ready
- Include TypeScript interfaces for all props
- Follow accessibility best practices
- Optimize for performance (avoid unnecessary re-renders)

Security:
- Validate and sanitize all inputs
- No hardcoded secrets or API keys
- Implement proper authentication checks
- Use HTTPS for all external API calls
</constraints>

<evals>
Functionality:
- [ ] Core feature works as specified
- [ ] Edge cases handled appropriately  
- [ ] Error states provide clear user feedback
- [ ] Loading states implemented correctly

Code Quality:
- [ ] TypeScript compiles without errors
- [ ] ESLint passes with zero warnings
- [ ] Unit tests cover main functionality
- [ ] No console errors in browser

Performance:
- [ ] Component renders in under 100ms
- [ ] No unnecessary re-renders
- [ ] Memory usage optimized
- [ ] Bundle size reasonable for functionality
</evals>
```

## Advanced Architecture Patterns

### 1. **Multi-Agent Architecture**
```xml
<role>
You are Agent Coordinator managing a team of specialized agents:
- Code Agent: Writes and refactors code
- Test Agent: Creates comprehensive tests  
- Review Agent: Performs security and quality reviews
- Deploy Agent: Handles CI/CD and deployment

Your job is to orchestrate these agents for complex development tasks.
</role>

<request>
Build a complete user authentication system with the following agents:
1. Code Agent: API endpoints and middleware
2. Test Agent: Unit and integration tests
3. Review Agent: Security audit
4. Deploy Agent: Docker containerization
</request>
```

### 2. **Context-Aware Architecture**
```xml
<role>
Senior Developer with deep knowledge of the current project:
- Codebase: React + TypeScript + Node.js
- Database: PostgreSQL with Prisma ORM
- Authentication: Auth0
- Hosting: AWS ECS with CloudFront CDN
- Team: 5 developers, following Scrum methodology
</role>

<constraints>
Project-Specific:
- Must integrate with existing Auth0 setup
- Follow established component patterns in /src/components
- Use existing API client in /src/services
- Maintain consistency with current TypeScript configuration
</constraints>
```

### 3. **Progressive Complexity Architecture**
```xml
<request>
Build this solution in 3 phases:

Phase 1: MVP - Basic functionality, no optimizations
Phase 2: Enhanced - Add error handling, loading states
Phase 3: Production - Performance optimization, full test coverage

After each phase, wait for approval before continuing.
</request>

<evals>
Phase 1 Complete:
- [ ] Core functionality working
- [ ] Basic TypeScript interfaces defined

Phase 2 Complete:
- [ ] Error handling implemented
- [ ] Loading states added
- [ ] User feedback for all actions

Phase 3 Complete:
- [ ] Performance optimized
- [ ] Comprehensive test suite
- [ ] Documentation complete
</evals>
```

## JSON Prompts: Structured Data Architecture

### Why JSON Prompts Matter

JSON prompts provide the ultimate structured communication format for AI systems. They eliminate ambiguity, ensure consistent data structures, and enable programmatic processing of AI responses.

**Benefits:**
- **100% Predictable Structure**: AI must follow exact JSON schema
- **Programmatic Processing**: Direct integration with code and APIs  
- **Complex Data Handling**: Nested objects, arrays, and typed fields
- **Validation Ready**: Built-in schema validation and error checking

### Basic JSON Prompt Structure

```json
{
  "role": "Senior Full-Stack Developer with expertise in React and Node.js",
  "task": {
    "type": "component_generation",
    "description": "Create a reusable DataTable component",
    "requirements": [
      "TypeScript interfaces",
      "Sorting functionality", 
      "Pagination support",
      "Error handling"
    ]
  },
  "output_format": {
    "structure": "component_package",
    "include": ["interface", "component", "tests", "story"],
    "code_style": "typescript_strict"
  },
  "constraints": {
    "max_lines_per_file": 200,
    "accessibility": "WCAG_2.1_AA",
    "performance": "react_memo_optimized"
  },
  "validation": {
    "typescript_compile": true,
    "eslint_pass": true,
    "test_coverage": 90
  }
}
```

### Advanced JSON Prompt Patterns

#### 1. **Multi-Component Generation**
```json
{
  "role": "React Architecture Expert",
  "project": {
    "name": "user_management_system",
    "components": [
      {
        "name": "UserCard",
        "purpose": "display_user_profile",
        "props": {
          "user": "User",
          "onEdit": "() => void",
          "onDelete": "() => void"
        },
        "features": ["avatar_display", "status_indicator", "action_menu"]
      },
      {
        "name": "UserList", 
        "purpose": "paginated_user_grid",
        "props": {
          "users": "User[]",
          "onUserClick": "(user: User) => void"
        },
        "features": ["virtualization", "search", "sorting"]
      }
    ]
  },
  "technical_specs": {
    "typescript": true,
    "testing": "react_testing_library",
    "styling": "styled_components",
    "state_management": "context_api"
  },
  "output_structure": {
    "format": "component_library",
    "include_shared": true,
    "generate_index": true
  }
}
```

#### 2. **API Development with Validation**
```json
{
  "role": "Backend API Architect",
  "api_specification": {
    "endpoint": "/api/users/{id}",
    "method": "PUT", 
    "purpose": "update_user_profile",
    "input_schema": {
      "type": "object",
      "required": ["name", "email"],
      "properties": {
        "name": {"type": "string", "minLength": 2, "maxLength": 50},
        "email": {"type": "string", "format": "email"},
        "role": {"type": "string", "enum": ["admin", "user", "viewer"]}
      }
    },
    "output_schema": {
      "success": {
        "type": "object",
        "properties": {
          "user": {"$ref": "#/definitions/User"},
          "updated_at": {"type": "string", "format": "date-time"}
        }
      },
      "error": {
        "type": "object", 
        "properties": {
          "code": {"type": "integer"},
          "message": {"type": "string"},
          "details": {"type": "array"}
        }
      }
    }
  },
  "implementation_requirements": {
    "validation": "joi_schema",
    "authentication": "jwt_required",
    "rate_limiting": "100_per_minute",
    "logging": "structured_json",
    "testing": "jest_supertest"
  },
  "quality_gates": {
    "security_scan": true,
    "performance_test": true,
    "integration_test": true
  }
}
```

#### 3. **Database Schema Design**
```json
{
  "role": "Database Architect",
  "schema_design": {
    "database": "postgresql",
    "tables": [
      {
        "name": "users",
        "purpose": "user_account_management", 
        "columns": [
          {"name": "id", "type": "uuid", "primary_key": true},
          {"name": "email", "type": "varchar(255)", "unique": true},
          {"name": "name", "type": "varchar(100)", "not_null": true},
          {"name": "created_at", "type": "timestamp", "default": "now()"}
        ],
        "indexes": [
          {"columns": ["email"], "type": "unique"},
          {"columns": ["created_at"], "type": "btree"}
        ]
      },
      {
        "name": "user_sessions",
        "purpose": "session_management",
        "columns": [
          {"name": "id", "type": "uuid", "primary_key": true},
          {"name": "user_id", "type": "uuid", "foreign_key": "users.id"},
          {"name": "token_hash", "type": "varchar(64)", "not_null": true},
          {"name": "expires_at", "type": "timestamp", "not_null": true}
        ]
      }
    ]
  },
  "migration_strategy": {
    "version_control": true,
    "rollback_plan": true,
    "data_migration": "bulk_insert_optimized"
  },
  "output_format": {
    "sql_files": true,
    "migration_scripts": true,
    "seed_data": true,
    "documentation": true
  }
}
```

### JSON Response Formatting

#### Requesting Structured Responses
```json
{
  "role": "Code Review Specialist",
  "task": "analyze_code_quality",
  "response_format": {
    "overall_score": "integer (1-10)",
    "critical_issues": [
      {
        "type": "security|performance|bug|maintainability",
        "severity": "critical|major|minor",
        "line_number": "integer",
        "description": "string",
        "solution": "string"
      }
    ],
    "suggestions": [
      {
        "category": "string",
        "improvement": "string",
        "impact": "high|medium|low"
      }
    ],
    "positive_aspects": ["string"],
    "action_items": [
      {
        "priority": "high|medium|low",
        "task": "string",
        "estimated_time": "string"
      }
    ]
  }
}
```

### Complex Workflow Orchestration

#### Multi-Agent JSON Coordination
```json
{
  "role": "Technical Lead",
  "workflow": {
    "name": "feature_development_pipeline",
    "agents": {
      "architect": {
        "role": "System Designer",
        "tasks": ["design_api", "define_data_models", "plan_components"],
        "dependencies": [],
        "outputs": ["api_spec", "database_schema", "component_tree"]
      },
      "developer": {
        "role": "Full-Stack Developer", 
        "tasks": ["implement_backend", "create_frontend", "write_tests"],
        "dependencies": ["architect.api_spec", "architect.database_schema"],
        "outputs": ["backend_code", "frontend_components", "test_suite"]
      },
      "reviewer": {
        "role": "Code Quality Specialist",
        "tasks": ["security_audit", "performance_review", "code_standards"],
        "dependencies": ["developer.backend_code", "developer.frontend_components"],
        "outputs": ["security_report", "performance_analysis", "quality_score"]
      }
    }
  },
  "coordination": {
    "execution_order": ["architect", "developer", "reviewer"],
    "quality_gates": {
      "architect_approval": "design_review_passed",
      "developer_complete": "all_tests_passing", 
      "reviewer_signoff": "quality_score_above_8"
    },
    "failure_handling": {
      "retry_count": 2,
      "escalation": "human_intervention"
    }
  }
}
```

### JSON Schema Validation in Prompts

#### Self-Validating Prompts
```json
{
  "role": "Full-Stack Developer",
  "task": "create_user_registration_api",
  "validation_schema": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "required": ["endpoint", "validation", "tests"],
    "properties": {
      "endpoint": {
        "type": "object",
        "required": ["path", "method", "handler"],
        "properties": {
          "path": {"type": "string", "pattern": "^/api/"},
          "method": {"type": "string", "enum": ["GET", "POST", "PUT", "DELETE"]},
          "handler": {"type": "string"}
        }
      },
      "validation": {
        "type": "object", 
        "required": ["input_schema", "sanitization"],
        "properties": {
          "input_schema": {"type": "object"},
          "sanitization": {"type": "boolean"}
        }
      },
      "tests": {
        "type": "array",
        "minItems": 3,
        "items": {
          "type": "object",
          "required": ["name", "type", "assertion"],
          "properties": {
            "name": {"type": "string"},
            "type": {"type": "string", "enum": ["unit", "integration", "security"]},
            "assertion": {"type": "string"}
          }
        }
      }
    }
  },
  "instructions": "Generate code that validates against the provided schema. Include schema validation in your response."
}
```

### Performance and Cost Optimization with JSON

#### Token-Efficient JSON Structure
```json
{
  "r": "React Dev", // role (abbreviated)
  "t": { // task
    "n": "UserCard", // name
    "p": "profile display", // purpose  
    "f": ["avatar", "edit", "delete"] // features
  },
  "o": { // output
    "ts": true, // typescript
    "test": true, // include tests
    "story": true // include storybook
  },
  "c": { // constraints
    "lines": 200, // max lines
    "perf": "memo", // performance requirement
    "a11y": "AA" // accessibility level
  }
}
```

### Integration with Development Tools

#### IDE Integration Pattern
```json
{
  "role": "Development Assistant",
  "context": {
    "current_file": "src/components/UserCard.tsx",
    "cursor_position": {"line": 42, "column": 15},
    "selected_text": "const handleEdit = ",
    "project_type": "react_typescript",
    "git_branch": "feature/user-management"
  },
  "task": {
    "type": "code_completion",
    "intent": "event_handler_implementation"
  },
  "output": {
    "format": "typescript_function",
    "include_types": true,
    "error_handling": true,
    "insert_at_cursor": true
  }
}
```

### Best Practices for JSON Prompts

#### 1. **Schema-First Design**
```json
{
  "instructions": "Always validate your JSON response against this schema before providing it",
  "schema": {
    "type": "object",
    "additionalProperties": false,
    "required": ["component", "tests", "documentation"],
    "properties": {
      "component": {"type": "string", "minLength": 10},
      "tests": {"type": "array", "minItems": 1},
      "documentation": {"type": "string", "minLength": 50}
    }
  }
}
```

#### 2. **Error Handling in JSON**
```json
{
  "error_handling": {
    "on_invalid_input": {
      "action": "return_error_object", 
      "format": {
        "success": false,
        "error": "string",
        "suggestions": ["string"]
      }
    },
    "on_partial_completion": {
      "action": "return_partial_with_status",
      "include_completion_percentage": true
    }
  }
}
```

#### 3. **Versioning and Compatibility**
```json
{
  "prompt_version": "2.1.0",
  "compatibility": {
    "min_model_version": "claude-3.5",
    "features_required": ["json_mode", "function_calling"]
  },
  "fallback_strategy": {
    "if_json_unsupported": "use_xml_tags",
    "if_complex_objects_fail": "flatten_structure"
  }
}
```

### Key JSON Prompt Advantages

1. **Structured Data**: Perfect for complex, nested information
2. **Programmatic Integration**: Direct API and database integration
3. **Schema Validation**: Built-in data quality assurance
4. **Type Safety**: Clear data types and constraints
5. **Automation Ready**: Perfect for CI/CD and automated workflows

## Prompt Modifiers: Fine-Tuning Control

### Output Length Modifiers
```xml
<personality>
Verbosity: Ultra-concise - maximum 1 sentence explanations, focus on code
</personality>

<!-- OR -->

<personality>
Verbosity: Detailed - provide comprehensive explanations with examples and reasoning
</personality>
```

### Code Style Modifiers
```xml
<constraints>
Code Style:
- Use functional components only (no classes)
- Prefer custom hooks over component state
- Use TypeScript strict mode with explicit return types
- Follow Airbnb ESLint configuration
- Maximum line length: 80 characters
</constraints>
```

### Risk Tolerance Modifiers
```xml
<personality>
Risk Tolerance: Conservative - prioritize stability and proven patterns over cutting-edge features
</personality>

<!-- OR -->

<personality>
Risk Tolerance: Innovative - suggest modern approaches and experimental features when appropriate
</personality>
```

## Taking Control: The Discipline Framework

### 1. **Template Generation Strategy**
Never start from scratch. Always generate templates first:

```bash
# Terminal command before starting ANY AI conversation
echo "Generate a template for: [YOUR_TASK]" | pbcopy
```

Example Templates to Generate:
- React component scaffolding
- API endpoint structure  
- Database schema design
- Test suite organization
- Configuration file templates

### 2. **Iterative Refinement Process**
```xml
<request>
Generate this solution in steps:
1. First, create the basic structure/template
2. Then, implement core functionality
3. Finally, add advanced features and optimizations

Stop after each step and wait for feedback.
</request>
```

### 3. **Context Preservation Techniques**
```xml
<constraints>
Context Management:
- Always reference previous decisions made in this conversation
- Maintain consistency with established patterns
- Build upon previously created components/functions
- If unsure about previous context, ask for clarification before proceeding
</constraints>
```

### 4. **Quality Gates**
```xml
<evals>
Before marking this task complete, verify:
- [ ] Code compiles without warnings
- [ ] All tests pass
- [ ] Security checklist reviewed
- [ ] Performance benchmarks met
- [ ] Documentation updated
- [ ] Peer review requested
</evals>
```

## The Discipline of Clear Communication

### What "Being Clear for AI" Means

1. **Specificity Over Assumptions**
```
Bad: "Make it look good"
Good: "Use Material Design 3 with primary color #1976d2, 16px border radius, and elevation level 2"
```

2. **Context Over Brevity**
```
Bad: "Fix the bug"
Good: "Fix the TypeError in UserService.authenticate() that occurs when email is null, causing the login form to crash"
```

3. **Examples Over Descriptions**
```
Bad: "Create a responsive layout"
Good: "Create a responsive layout: 3 columns on desktop (1200px+), 2 columns on tablet (768px+), 1 column on mobile (<768px)"
```

### Advanced Clarity Techniques

#### 1. **State-Based Specifications**
```xml
<request>
Create a button component with these states:
- Default: Blue background (#1976d2), white text, 8px padding
- Hover: Darker blue background (#1565c0), same text and padding
- Pressed: Even darker blue (#0d47a1), slightly smaller (transform: scale(0.98))
- Disabled: Gray background (#e0e0e0), light gray text (#9e9e9e), cursor: not-allowed
- Loading: Show spinner icon, disable interaction, maintain button size
</request>
```

#### 2. **Data Flow Specifications**  
```xml
<request>
Build an API endpoint with this exact flow:
1. Receive POST request at /api/users with { name, email, role }
2. Validate: name (required, 2-50 chars), email (valid format), role (enum: 'admin'|'user')
3. Check if email already exists in database
4. If exists: return 409 with { error: "Email already registered" }
5. If new: hash password, save to database, return 201 with { id, name, email, role }
6. On any error: log to console, return 500 with { error: "Internal server error" }
</request>
```

#### 3. **Integration Specifications**
```xml
<constraints>
Integration Requirements:
- Must work with existing AuthContext (useAuth hook)
- Use established API client (apiClient.post method)  
- Follow current error handling pattern (ErrorBoundary + toast notifications)
- Maintain consistency with UserCard component styling
- Integrate with current routing (React Router v6)
</constraints>
```

## Common Architecture Anti-Patterns

### ❌ The Vague Request
```xml
<request>
Make the app better
</request>
```

### ✅ The Specific Request  
```xml
<request>
Optimize the UserDashboard component performance:
1. Implement React.memo for unnecessary re-renders
2. Add useMemo for expensive calculations (user stats aggregation)
3. Implement virtualization for user list (1000+ items)
4. Add loading skeletons to improve perceived performance
</request>
```

### ❌ The Missing Context
```xml
<role>
Developer
</role>
```

### ✅ The Rich Context
```xml
<role>
Senior React Developer working on an enterprise SaaS platform with:
- 50,000+ daily active users
- Real-time collaboration features
- Strict security requirements (SOC 2 compliance)
- Performance targets: < 2s load times, 99.9% uptime
- Team: 12 developers across 3 time zones
</role>
```

## Key Takeaways

1. **6-Part Architecture gives you complete control**: Role, Personality, Request, Format, Constraints, Evals
2. **Specificity beats cleverness**: Clear, detailed prompts produce better results than clever or brief ones
3. **Templates prevent starting from scratch**: Always generate structure first, then fill in details
4. **Constraints are features**: They guide AI toward your desired outcome
5. **Evals ensure quality**: Define success criteria before implementation begins

## Next Steps

You now have complete control over AI behavior through advanced prompt architecture. The final step is developing the discipline and practical techniques to apply this systematically in your development workflow.

---

*Master the architecture, master the AI. With these 6 components, you transform unpredictable AI responses into a precise, controllable development tool.*