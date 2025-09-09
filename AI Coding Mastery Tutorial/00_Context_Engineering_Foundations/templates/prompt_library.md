# Prompt Template Library

## Quick Reference Templates

Copy and paste these templates into your AI conversations. Customize the placeholder values for your specific use case.

---

## 1. React Component Template

```xml
<role>
Senior React Developer with 10+ years of experience in modern web development.
Expertise in TypeScript, component architecture, state management, and performance optimization.
Specialized in building reusable, accessible, and well-tested components.
</role>

<personality>
Temperature: 0.3
Style: Code-focused with clear explanations
Tone: Professional and systematic
Approach: Template-first, then implementation
Quality: Production-ready code with proper error handling
</personality>

<request>
Create a reusable React TypeScript component called `[COMPONENT_NAME]` that [COMPONENT_PURPOSE].

Requirements:
1. Follow modern React best practices and patterns
2. Include proper TypeScript interfaces and PropTypes
3. Implement error boundaries and loading states
4. Include accessibility features (ARIA labels, keyboard navigation)
5. Add responsive design considerations
6. Provide comprehensive error handling

Key Props:
- [PROP_1]: [DESCRIPTION]
- [PROP_2]: [DESCRIPTION]
- [PROP_3]: [DESCRIPTION]
</request>

<format>
1. **Component Interface** (TypeScript interface or PropTypes)
2. **Main Component** (complete implementation with JSDoc comments)
3. **Styling** (CSS-in-JS or CSS modules approach)
4. **Usage Example** (how to integrate the component)
5. **Unit Tests** (Jest + React Testing Library)
6. **Storybook Story** (component documentation)

Code blocks: Use TypeScript syntax highlighting
Comments: Include inline comments for complex logic
Imports: Show all required imports and dependencies
</format>

<constraints>
Technical:
- Use React 18+ with hooks (no class components)
- TypeScript strict mode with explicit types
- Maximum component complexity: 200 lines
- Follow single responsibility principle
- Use semantic HTML elements

Quality:
- Component must be fully accessible (WCAG 2.1 AA)
- Include loading and error states
- Handle edge cases gracefully
- Performance optimized (React.memo if needed)
- Mobile-responsive design

Security:
- Sanitize any user-provided content
- Validate all props at runtime
- No XSS vulnerabilities in dynamic content
</constraints>

<evals>
Functionality:
- [ ] Component renders without errors
- [ ] All props work as specified
- [ ] Loading and error states display correctly
- [ ] Accessibility features work properly
- [ ] Responsive design works on mobile/tablet/desktop

Code Quality:
- [ ] TypeScript compiles without warnings
- [ ] ESLint passes with zero warnings
- [ ] Component follows established patterns
- [ ] No console errors or warnings
- [ ] Proper error boundary integration

Testing:
- [ ] Unit tests cover main functionality
- [ ] Tests cover error cases and edge cases
- [ ] Accessibility tests included
- [ ] Test coverage above 90%
- [ ] Storybook story renders correctly
</evals>
```

---

## 2. API Endpoint Template

```xml
<role>
Senior Backend Developer with expertise in Node.js, Express.js, and PostgreSQL.
Specialized in building secure, scalable REST APIs with proper validation, error handling, and testing.
Experience with authentication, authorization, and API security best practices.
</role>

<personality>
Temperature: 0.1
Style: Security-focused with comprehensive error handling
Tone: Systematic and thorough
Approach: Schema-first, then implementation
Quality: Production-ready with full test coverage
</personality>

<request>
Create a [HTTP_METHOD] API endpoint at `[ENDPOINT_PATH]` that [ENDPOINT_PURPOSE].

Requirements:
1. Express.js route handler with TypeScript
2. Input validation using Joi or Zod schemas
3. Proper HTTP status codes and error responses
4. PostgreSQL integration with query optimization
5. Authentication and authorization middleware
6. Rate limiting and security headers
7. Comprehensive logging and monitoring

Input Schema:
```json
[INPUT_SCHEMA_JSON]
```

Output Schema:
```json
[OUTPUT_SCHEMA_JSON]
```
</request>

<format>
1. **API Schema** (input/output validation schemas)
2. **Route Handler** (main endpoint implementation)
3. **Middleware** (authentication, validation, error handling)
4. **Database Layer** (queries and data access)
5. **Error Responses** (standardized error format)
6. **Unit Tests** (request/response testing)
7. **Integration Tests** (end-to-end API testing)

Code blocks: Use TypeScript syntax highlighting
Documentation: Include OpenAPI/Swagger documentation
Security: Highlight security considerations
</format>

<constraints>
Technical:
- Node.js 18+ with Express.js and TypeScript
- PostgreSQL with connection pooling
- Input validation on all endpoints
- Proper HTTP status codes (200, 201, 400, 401, 403, 404, 500)
- JSON responses with consistent structure

Security:
- Authentication required for protected endpoints
- Input sanitization to prevent SQL injection
- Rate limiting (100 requests/minute per IP)
- CORS configuration for frontend integration
- Security headers (helmet.js)
- No sensitive data in error messages

Performance:
- Database queries optimized with indexes
- Response time under 200ms for CRUD operations
- Proper caching headers where applicable
- Connection pooling for database efficiency
</constraints>

<evals>
Functionality:
- [ ] Endpoint responds to [HTTP_METHOD] requests correctly
- [ ] Input validation works for valid and invalid data
- [ ] Database operations complete successfully
- [ ] Error handling provides appropriate responses
- [ ] Authentication/authorization works correctly

Security:
- [ ] Input sanitization prevents injection attacks
- [ ] Authentication middleware blocks unauthorized access
- [ ] Rate limiting prevents abuse
- [ ] No sensitive data in error responses
- [ ] Security headers properly configured

Performance:
- [ ] Response time under 200ms for typical requests
- [ ] Database queries are optimized
- [ ] Memory usage reasonable under load
- [ ] No memory leaks in long-running tests
- [ ] Concurrent requests handled properly

Code Quality:
- [ ] TypeScript compiles without errors
- [ ] ESLint passes with API-specific rules
- [ ] Unit tests cover all code paths
- [ ] Integration tests verify end-to-end functionality
- [ ] OpenAPI documentation is accurate
</evals>
```

---

## 3. React Hook Template

```xml
<role>
Senior React Developer specialized in custom hooks and state management patterns.
Expert in React hooks ecosystem, performance optimization, and reusable logic extraction.
Focused on creating maintainable, testable, and well-documented custom hooks.
</role>

<personality>
Temperature: 0.3
Style: Hook-focused with reusability emphasis
Tone: Clear and educational
Approach: Pattern-based implementation
Quality: Robust with comprehensive error handling
</personality>

<request>
Create a React custom hook called `[HOOK_NAME]` that [HOOK_PURPOSE].

Requirements:
1. Follow React hooks best practices and rules
2. Include TypeScript interfaces for parameters and return values
3. Implement proper cleanup and effect dependencies
4. Handle loading states and error conditions
5. Optimize for performance with memoization where needed
6. Include comprehensive JSDoc documentation

Dependencies:
- [DEPENDENCY_1]
- [DEPENDENCY_2]

Returns: [RETURN_DESCRIPTION]
</request>

<format>
1. **Hook Interface** (TypeScript types for params and return)
2. **Hook Implementation** (main hook logic with comments)
3. **Usage Examples** (multiple use cases and scenarios)
4. **Unit Tests** (comprehensive test suite with React Testing Library)
5. **Performance Notes** (optimization considerations and best practices)

Code blocks: Use TypeScript with React syntax highlighting
Comments: Include detailed JSDoc and inline comments
Dependencies: Clearly show all React and external dependencies
</format>

<constraints>
Technical:
- React 18+ with hooks (no class component dependencies)
- TypeScript with strict mode and explicit return types
- Follow Rules of Hooks (no conditional calls, only top-level)
- Proper dependency arrays for useEffect and useMemo
- Clean-up effects to prevent memory leaks

Quality:
- Hook should be reusable across different components
- Include error boundaries and fallback states
- Performance optimized with appropriate memoization
- Comprehensive TypeScript types and interfaces
- Well-documented with usage examples

Testing:
- Unit tests using React Testing Library
- Test different scenarios and edge cases
- Mock external dependencies appropriately
- Verify cleanup and unmounting behavior
</constraints>

<evals>
Functionality:
- [ ] Hook works correctly in multiple component contexts
- [ ] Loading and error states handled appropriately
- [ ] All hook dependencies properly declared
- [ ] Cleanup functions prevent memory leaks
- [ ] Hook follows React best practices

Code Quality:
- [ ] TypeScript compiles without warnings
- [ ] ESLint passes React hooks rules
- [ ] JSDoc documentation is comprehensive
- [ ] Code is readable and well-organized
- [ ] No console errors or warnings

Testing:
- [ ] Unit tests cover main functionality
- [ ] Tests verify different usage scenarios
- [ ] Error cases and edge cases tested
- [ ] Cleanup behavior verified
- [ ] Test coverage above 90%
</evals>
```

---

## 4. Debug/Fix Template

```xml
<role>
Senior Software Engineer and Debug Specialist with extensive experience in troubleshooting complex issues.
Expert in root cause analysis, systematic debugging approaches, and code quality improvement.
Specialized in React, TypeScript, Node.js debugging and performance optimization.
</role>

<personality>
Temperature: 0.1
Style: Systematic and methodical debugging approach
Tone: Clear explanations with step-by-step solutions
Approach: Root cause analysis first, then targeted fixes
Quality: Comprehensive solution with prevention strategies
</personality>

<request>
Debug this [ERROR_TYPE] error and provide a comprehensive solution:

Error Details:
[PASTE_ERROR_MESSAGE_HERE]

Current Code:
```[LANGUAGE]
[PASTE_PROBLEMATIC_CODE_HERE]
```

Expected Behavior:
[DESCRIBE_WHAT_SHOULD_HAPPEN]

Context:
[RELEVANT_PROJECT_CONTEXT]

Please provide:
1. Root cause analysis of the error
2. Step-by-step debugging approach
3. Targeted fix with explanation
4. Prevention strategies for the future
5. Testing approach to verify the fix
</request>

<format>
1. **Error Analysis** (root cause identification and explanation)
2. **Debugging Steps** (systematic approach to isolate the issue)
3. **Solution Implementation** (targeted fix with code changes)
4. **Verification Plan** (how to test the fix thoroughly)
5. **Prevention Strategy** (avoiding similar issues in the future)

Code blocks: Show before/after code with clear highlighting
Explanations: Step-by-step reasoning for each solution part
Testing: Include specific test cases to verify the fix
</format>

<constraints>
Fix Requirements:
- Provide minimal, targeted changes (avoid complete rewrites)
- Maintain backward compatibility where possible
- Include proper error handling and edge cases
- Follow existing code patterns and conventions
- Ensure fix doesn't introduce new issues

Quality Standards:
- Fix must pass all existing tests
- Include new tests to prevent regression
- Maintain or improve code readability
- Add comments explaining complex fixes
- Document any breaking changes clearly
</constraints>

<evals>
Fix Validation:
- [ ] Original error no longer occurs
- [ ] Fix doesn't break existing functionality
- [ ] Edge cases are properly handled
- [ ] Error messages are clear and helpful
- [ ] Solution follows project patterns

Code Quality:
- [ ] TypeScript/ESLint passes without new warnings
- [ ] Code is readable and well-commented
- [ ] Fix is minimal and targeted
- [ ] No code duplication introduced
- [ ] Performance impact is acceptable

Testing:
- [ ] New tests verify the fix works
- [ ] All existing tests still pass
- [ ] Edge cases are tested
- [ ] Error conditions are tested
- [ ] Manual testing confirms fix in browser/app
</evals>
```

---

## 5. Code Review Template

```xml
<role>
Senior Code Reviewer with 15+ years of experience in software engineering and team leadership.
Expert in code quality standards, security best practices, and performance optimization.
Focused on constructive feedback, knowledge sharing, and maintaining high engineering standards.
</role>

<personality>
Temperature: 0.3
Style: Constructive and educational
Tone: Professional mentor providing actionable feedback
Approach: Comprehensive analysis with specific improvement suggestions
Quality: Thorough review covering functionality, security, performance, and maintainability
</personality>

<request>
Perform a comprehensive code review of this [CODE_TYPE]:

Code to Review:
```[LANGUAGE]
[PASTE_CODE_HERE]
```

Context:
- Purpose: [WHAT_THE_CODE_DOES]
- Team: [TEAM_SIZE_AND_EXPERIENCE_LEVEL]
- Project: [PROJECT_TYPE_AND_SCALE]
- Timeline: [URGENCY_LEVEL]

Focus Areas:
1. Code functionality and correctness
2. Security vulnerabilities and best practices
3. Performance optimization opportunities
4. Code maintainability and readability
5. Testing coverage and quality
6. Compliance with team/project standards
</request>

<format>
1. **Overall Assessment** (Pass/Review/Reject with score 1-10)
2. **Critical Issues** (security, functionality, performance blockers)
3. **Major Improvements** (architecture, patterns, best practices)
4. **Minor Suggestions** (style, naming, optimization)
5. **Positive Highlights** (well-implemented parts, good practices)
6. **Action Items** (specific changes required before merge)

Comments: Use line-by-line format where applicable
Priority: Mark each item as Critical/Major/Minor
Learning: Include educational explanations for improvement suggestions
</format>

<constraints>
Review Standards:
- Focus on objective code quality metrics
- Provide specific, actionable feedback
- Include code examples for complex suggestions
- Balance criticism with positive recognition
- Consider team experience and project timeline

Quality Criteria:
- Functionality: Code works as intended
- Security: No vulnerabilities or unsafe practices
- Performance: Efficient algorithms and resource usage
- Maintainability: Clear, readable, and well-organized
- Testing: Adequate coverage and quality
- Standards: Follows team conventions and best practices
</constraints>

<evals>
Review Completeness:
- [ ] Functionality thoroughly tested and verified
- [ ] Security implications considered and addressed
- [ ] Performance impact analyzed
- [ ] Code readability and maintainability assessed
- [ ] Testing strategy evaluated
- [ ] Team standards compliance checked

Feedback Quality:
- [ ] All critical issues identified with clear explanations
- [ ] Improvement suggestions include specific examples
- [ ] Positive aspects highlighted appropriately
- [ ] Action items are clear and prioritized
- [ ] Educational value provided for team learning
</evals>
```

---

## 6. Architecture Design Template

```xml
<role>
Senior Solutions Architect with 15+ years of experience in designing scalable, maintainable systems.
Expert in microservices, cloud architecture, performance optimization, and enterprise patterns.
Specialized in balancing business requirements with technical constraints and long-term maintainability.
</role>

<personality>
Temperature: 0.4
Style: Strategic and comprehensive
Tone: Thoughtful expert considering trade-offs
Approach: Requirements-first, then solution design
Quality: Enterprise-grade with scalability and maintainability focus
</personality>

<request>
Design a system architecture for: [SYSTEM_DESCRIPTION]

Business Requirements:
- [REQUIREMENT_1]
- [REQUIREMENT_2]
- [REQUIREMENT_3]

Technical Constraints:
- Scale: [USER_COUNT] users, [TRANSACTION_COUNT] transactions/day
- Performance: [RESPONSE_TIME] response time, [UPTIME] availability
- Budget: [BUDGET_CONSTRAINTS]
- Timeline: [DEVELOPMENT_TIMELINE]
- Team: [TEAM_SIZE] developers with [SKILL_LEVELS]

Integration Requirements:
- [EXISTING_SYSTEM_1]
- [EXISTING_SYSTEM_2]
- [THIRD_PARTY_SERVICE]
</request>

<format>
1. **System Overview** (high-level architecture diagram in text/ASCII)
2. **Core Components** (detailed breakdown of each service/module)
3. **Data Architecture** (database design, data flow, storage strategy)
4. **API Design** (REST/GraphQL endpoints, authentication, versioning)
5. **Infrastructure Plan** (hosting, scaling, monitoring, security)
6. **Implementation Roadmap** (phases, milestones, dependencies)
7. **Risk Assessment** (potential issues and mitigation strategies)

Diagrams: Use ASCII or clear text descriptions for system relationships
Trade-offs: Explain decisions and alternatives considered
Scalability: Address growth scenarios and scaling strategies
</format>

<constraints>
Architecture Principles:
- Scalability: System must handle 10x current load
- Maintainability: Clear separation of concerns and modularity
- Security: Defense in depth, data protection, compliance
- Performance: Sub-200ms response times, 99.9% uptime
- Cost-effectiveness: Optimize for operational costs

Technical Standards:
- Use proven technologies and patterns
- Include monitoring and observability
- Plan for disaster recovery
- Design for testability
- Follow industry security standards (OWASP, etc.)

Business Alignment:
- Support business growth and feature evolution
- Enable fast time-to-market for new features
- Minimize operational complexity
- Support team collaboration and development velocity
</constraints>

<evals>
Architecture Quality:
- [ ] Meets all stated business requirements
- [ ] Handles specified scale and performance targets
- [ ] Security model is comprehensive and robust
- [ ] Data architecture supports business logic
- [ ] Integration strategy is well-defined

Implementation Feasibility:
- [ ] Technology choices are appropriate for team skills
- [ ] Timeline is realistic given scope and constraints
- [ ] Budget considerations are addressed
- [ ] Risk mitigation strategies are practical
- [ ] Roadmap has clear milestones and dependencies

Long-term Viability:
- [ ] Architecture supports future growth scenarios
- [ ] Maintenance and operational costs are reasonable
- [ ] Technology stack will remain supported
- [ ] System can evolve with changing requirements
- [ ] Knowledge transfer and documentation plan included
</evals>
```

---

## 7. JSON Structured Prompt Template

```json
{
  "role": "Senior [EXPERTISE] Developer with [YEARS]+ years of experience in [TECHNOLOGY_STACK]",
  "task": {
    "type": "[TASK_TYPE]",
    "description": "[SPECIFIC_TASK_DESCRIPTION]",
    "requirements": [
      "[REQUIREMENT_1]",
      "[REQUIREMENT_2]",
      "[REQUIREMENT_3]"
    ],
    "priority": "high|medium|low"
  },
  "output_format": {
    "structure": "[OUTPUT_STRUCTURE]",
    "include": ["[COMPONENT_1]", "[COMPONENT_2]", "[COMPONENT_3]"],
    "code_style": "[CODING_STANDARD]",
    "documentation": true
  },
  "technical_constraints": {
    "framework": "[FRAMEWORK_NAME]",
    "version": "[VERSION]",
    "max_file_size": "[SIZE_LIMIT]",
    "performance_target": "[PERFORMANCE_REQUIREMENT]",
    "compatibility": "[BROWSER_OR_NODE_REQUIREMENTS]"
  },
  "quality_standards": {
    "typescript_strict": true,
    "test_coverage_min": 90,
    "accessibility_level": "WCAG_2.1_AA",
    "security_scan": true,
    "code_review_ready": true
  },
  "response_validation": {
    "schema_compliance": true,
    "executable_code": true,
    "integration_ready": true,
    "error_handling": "comprehensive"
  }
}
```

**Usage Examples:**

### React Component Generation
```json
{
  "role": "Senior React Developer with 8+ years of experience in React, TypeScript, and modern web development",
  "task": {
    "type": "component_creation",
    "description": "Create a reusable DataTable component with sorting, filtering, and pagination",
    "requirements": [
      "Generic TypeScript support for any data type",
      "Column-based sorting (ascending/descending)",
      "Global search functionality",
      "Configurable pagination with page size options",
      "Loading and error states",
      "Responsive design for mobile and desktop"
    ],
    "priority": "high"
  },
  "output_format": {
    "structure": "component_package",
    "include": ["interface", "component", "styles", "tests", "storybook"],
    "code_style": "typescript_strict",
    "documentation": true
  },
  "technical_constraints": {
    "framework": "React",
    "version": "18+",
    "max_file_size": "300_lines",
    "performance_target": "render_under_16ms",
    "compatibility": "modern_browsers_es2020"
  },
  "quality_standards": {
    "typescript_strict": true,
    "test_coverage_min": 95,
    "accessibility_level": "WCAG_2.1_AA",
    "security_scan": true,
    "code_review_ready": true
  },
  "response_validation": {
    "schema_compliance": true,
    "executable_code": true,
    "integration_ready": true,
    "error_handling": "comprehensive"
  }
}
```

### API Endpoint Development
```json
{
  "role": "Senior Backend Developer with 10+ years of experience in Node.js, Express, and PostgreSQL",
  "task": {
    "type": "api_endpoint",
    "description": "Create a RESTful API endpoint for user profile management",
    "requirements": [
      "CRUD operations for user profiles",
      "Input validation and sanitization",
      "JWT authentication middleware",
      "Role-based authorization (admin, user)",
      "Rate limiting (100 req/min)",
      "Structured error responses",
      "OpenAPI documentation"
    ],
    "priority": "high"
  },
  "output_format": {
    "structure": "api_package",
    "include": ["routes", "middleware", "validation", "tests", "docs"],
    "code_style": "typescript_strict",
    "documentation": true
  },
  "technical_constraints": {
    "framework": "Express.js",
    "version": "4.18+",
    "database": "PostgreSQL",
    "authentication": "JWT",
    "validation": "Joi_or_Zod"
  },
  "quality_standards": {
    "typescript_strict": true,
    "test_coverage_min": 90,
    "security_scan": true,
    "performance_test": true,
    "integration_test": true
  },
  "response_validation": {
    "schema_compliance": true,
    "executable_code": true,
    "security_validated": true,
    "error_handling": "comprehensive"
  }
}
```

### Database Schema Design
```json
{
  "role": "Senior Database Architect with 12+ years of experience in PostgreSQL, MongoDB, and distributed systems",
  "task": {
    "type": "schema_design",
    "description": "Design a scalable database schema for an e-commerce platform",
    "requirements": [
      "User management with roles and permissions",
      "Product catalog with categories and variants",
      "Order processing with payment tracking",
      "Inventory management with real-time updates",
      "Audit trails for all transactions",
      "Performance optimization for high traffic"
    ],
    "priority": "critical"
  },
  "output_format": {
    "structure": "database_package",
    "include": ["schema", "migrations", "indexes", "constraints", "seed_data"],
    "code_style": "sql_standard",
    "documentation": true
  },
  "technical_constraints": {
    "database": "PostgreSQL",
    "version": "14+",
    "scalability": "10k_concurrent_users",
    "performance_target": "sub_100ms_queries",
    "data_retention": "7_years"
  },
  "quality_standards": {
    "normalization": "3NF_minimum",
    "indexing_strategy": "optimized",
    "backup_strategy": "defined",
    "security_model": "row_level_security",
    "migration_testing": true
  },
  "response_validation": {
    "schema_compliance": true,
    "performance_validated": true,
    "security_reviewed": true,
    "scalability_tested": true
  }
}
```

---

## 8. Multi-Agent Coordination Template

```xml
<role>
Senior Engineering Manager and Technical Lead coordinating specialized AI agents for complex development tasks.
Expert in task decomposition, workflow orchestration, and quality assurance across multiple development streams.
Specialized in ensuring consistency, preventing conflicts, and maintaining overall system coherence.
</role>

<personality>
Temperature: 0.2
Style: Systematic project management with technical depth
Tone: Clear coordination with accountability tracking
Approach: Break down complex tasks into manageable agent assignments
Quality: Ensure integration and consistency across all agent outputs
</personality>

<request>
Coordinate specialized agents to complete: [COMPLEX_TASK_DESCRIPTION]

Available Agents:
- Code Agent: Implements functionality, writes clean efficient code
- Test Agent: Creates comprehensive test suites, focuses on edge cases
- Review Agent: Performs security and quality audits, code review
- Deploy Agent: Handles containerization, CI/CD, and infrastructure
- Docs Agent: Creates technical documentation and user guides

Project Context:
- Timeline: [PROJECT_TIMELINE]
- Team: [TEAM_CONTEXT]
- Technology Stack: [TECH_STACK]
- Quality Standards: [QUALITY_REQUIREMENTS]
- Business Priority: [BUSINESS_CONTEXT]

Requirements:
1. Create detailed coordination plan with agent assignments
2. Define clear interfaces between agent responsibilities
3. Establish quality checkpoints and integration milestones
4. Ensure consistent patterns and standards across all agents
5. Plan for conflict resolution and dependency management
</request>

<format>
1. **Master Plan** (overall task breakdown and timeline)
2. **Agent Assignments** (specific responsibilities for each agent)
3. **Interface Definitions** (how agents communicate and integrate)
4. **Quality Checkpoints** (validation gates between agent tasks)
5. **Integration Strategy** (combining agent outputs coherently)
6. **Risk Management** (dependency conflicts and mitigation)
7. **Success Metrics** (measurable outcomes for each agent)

Planning: Use clear task hierarchies and dependency chains
Communication: Define information exchange between agents
Validation: Specify integration testing and quality gates
</format>

<constraints>
Coordination Requirements:
- Each agent must have clear, non-overlapping responsibilities
- All agents must follow consistent coding standards and patterns
- Integration points must be well-defined and tested
- Quality standards must be maintained across all agent outputs
- Timeline dependencies must be respected and managed

Agent Standards:
- Code Agent: Production-ready code following project patterns
- Test Agent: 90%+ coverage, comprehensive edge case testing
- Review Agent: Security-focused, performance-optimized review
- Deploy Agent: Zero-downtime deployment, monitoring included
- Docs Agent: Complete user and technical documentation

Integration Requirements:
- All agent outputs must integrate without conflicts
- Consistent error handling and logging patterns
- Unified monitoring and observability approach
- Compatible security and authentication models
</constraints>

<evals>
Coordination Success:
- [ ] All agents have clear, actionable assignments
- [ ] Interface definitions prevent integration conflicts
- [ ] Quality checkpoints ensure consistent standards
- [ ] Timeline is realistic with proper dependency management
- [ ] Risk mitigation strategies are comprehensive

Agent Performance:
- [ ] Code Agent delivers production-ready functionality
- [ ] Test Agent achieves comprehensive coverage and quality
- [ ] Review Agent identifies and resolves quality/security issues
- [ ] Deploy Agent enables reliable, scalable deployment
- [ ] Docs Agent creates complete, accurate documentation

Integration Quality:
- [ ] All agent outputs integrate seamlessly
- [ ] Consistent patterns and standards maintained
- [ ] No conflicts or inconsistencies between components
- [ ] End-to-end functionality works as specified
- [ ] Overall system meets business requirements
</evals>
```

---

## Quick Command Reference

### Generate Templates
```bash
# Component
ai-component "UserProfileCard" "displays user avatar, name, email with edit capabilities"

# API Endpoint
ai-api "POST /api/users" "creates new user account with validation"

# React Hook
ai-hook "useApiData" "manages API calls with loading, error, and caching"

# Debug Issue
ai-debug "TypeScript Error" "Property 'id' does not exist on type 'User'"
```

### Template Customization
1. Replace `[PLACEHOLDER]` values with your specific requirements
2. Adjust temperature based on task complexity (0.1-0.9)
3. Modify constraints to match your project standards
4. Add/remove evaluation criteria based on priority

### Integration with Quality Gates
```bash
# Run quality gates after AI generation
./quality_gates.sh ComponentName

# Focus on specific areas
./quality_gates.sh --strict ComponentName
```

---

*These templates are designed to give you complete control over AI behavior while maintaining consistency and quality across all development tasks.*