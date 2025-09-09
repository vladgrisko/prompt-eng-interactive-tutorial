#!/usr/bin/env python3
"""
AI Prompt Template Generator

This module provides templates and utilities for generating structured AI prompts
following the 6-part architecture: Role, Personality, Request, Format, Constraints, Evals.

Usage:
    from prompt_templates import PromptGenerator, ComponentPrompt, APIPrompt
    
    generator = PromptGenerator()
    prompt = generator.generate_component_prompt("UserCard", "display user profile")
    print(prompt.render())
"""

from typing import Dict, List, Optional, Union
from dataclasses import dataclass
from enum import Enum
import json


class PromptType(Enum):
    """Types of AI prompts for different development tasks."""
    COMPONENT = "component"
    API = "api"
    HOOK = "hook" 
    TEST = "test"
    DEBUG = "debug"
    REVIEW = "review"
    ARCHITECTURE = "architecture"
    JSON = "json"


class Temperature(Enum):
    """Temperature settings for different types of tasks."""
    DETERMINISTIC = 0.1  # Code generation, debugging
    BALANCED = 0.3       # Feature development, refactoring
    CREATIVE = 0.6       # Architecture design, problem solving
    EXPLORATORY = 0.9    # Brainstorming, research


@dataclass
class PromptSection:
    """Individual section of the 6-part prompt architecture."""
    name: str
    content: str
    
    def render(self) -> str:
        return f"<{self.name.lower()}>\n{self.content}\n</{self.name.lower()}>"


class BasePrompt:
    """Base class for all AI prompts following 6-part architecture."""
    
    def __init__(self):
        self.role: Optional[PromptSection] = None
        self.personality: Optional[PromptSection] = None
        self.request: Optional[PromptSection] = None
        self.format: Optional[PromptSection] = None
        self.constraints: Optional[PromptSection] = None
        self.evals: Optional[PromptSection] = None
    
    def render(self) -> str:
        """Render complete prompt with all sections."""
        sections = []
        for section in [self.role, self.personality, self.request, 
                       self.format, self.constraints, self.evals]:
            if section:
                sections.append(section.render())
        return "\n\n".join(sections)
    
    def save_template(self, filename: str) -> None:
        """Save prompt template to file."""
        with open(filename, 'w') as f:
            f.write(self.render())


class ComponentPrompt(BasePrompt):
    """Template for React component generation prompts."""
    
    def __init__(self, component_name: str, purpose: str, 
                 props: Optional[List[str]] = None,
                 framework: str = "React",
                 typescript: bool = True):
        super().__init__()
        
        self.component_name = component_name
        self.purpose = purpose
        self.props = props or []
        self.framework = framework
        self.typescript = typescript
        
        self._build_sections()
    
    def _build_sections(self) -> None:
        """Build all prompt sections for component generation."""
        
        # Role Section
        role_content = f"""Senior {self.framework} Developer with 10+ years of experience in modern web development.
Expertise in {'TypeScript, ' if self.typescript else ''}component architecture, state management, and performance optimization.
Specialized in building reusable, accessible, and well-tested components."""
        
        self.role = PromptSection("role", role_content)
        
        # Personality Section
        personality_content = f"""Temperature: {Temperature.BALANCED.value}
Style: Code-focused with clear explanations
Tone: Professional and systematic
Approach: Template-first, then implementation
Quality: Production-ready code with proper error handling"""
        
        self.personality = PromptSection("personality", personality_content)
        
        # Request Section
        props_section = ""
        if self.props:
            props_list = "\n".join([f"- {prop}" for prop in self.props])
            props_section = f"\nKey Props:\n{props_list}"
        
        request_content = f"""Create a reusable {self.framework} {'TypeScript ' if self.typescript else ''}component called `{self.component_name}` that {self.purpose}.

Requirements:
1. Follow modern {self.framework} best practices and patterns
2. Include proper {'TypeScript interfaces and ' if self.typescript else ''}PropTypes
3. Implement error boundaries and loading states
4. Include accessibility features (ARIA labels, keyboard navigation)
5. Add responsive design considerations
6. Provide comprehensive error handling{props_section}"""
        
        self.request = PromptSection("request", request_content)
        
        # Format Section
        format_content = """1. **Component Interface** (TypeScript interface or PropTypes)
2. **Main Component** (complete implementation with JSDoc comments)
3. **Styling** (CSS-in-JS or CSS modules approach)
4. **Usage Example** (how to integrate the component)
5. **Unit Tests** (Jest + React Testing Library)
6. **Storybook Story** (component documentation)

Code blocks: Use appropriate syntax highlighting
Comments: Include inline comments for complex logic
Imports: Show all required imports and dependencies"""
        
        self.format = PromptSection("format", format_content)
        
        # Constraints Section
        constraints_content = f"""Technical:
- Use {self.framework} 18+ with hooks (no class components)
- {'TypeScript strict mode with explicit types' if self.typescript else 'PropTypes for runtime type checking'}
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
- No XSS vulnerabilities in dynamic content"""
        
        self.constraints = PromptSection("constraints", constraints_content)
        
        # Evals Section
        evals_content = f"""Functionality:
- [ ] Component renders without errors
- [ ] All props work as specified
- [ ] Loading and error states display correctly
- [ ] Accessibility features work properly
- [ ] Responsive design works on mobile/tablet/desktop

Code Quality:
- [ ] {'TypeScript compiles without warnings' if self.typescript else 'PropTypes validation works correctly'}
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

Performance:
- [ ] Component renders in under 16ms
- [ ] No unnecessary re-renders
- [ ] Memory usage optimized
- [ ] Bundle size reasonable for functionality"""
        
        self.evals = PromptSection("evals", evals_content)


class APIPrompt(BasePrompt):
    """Template for API endpoint generation prompts."""
    
    def __init__(self, endpoint_path: str, method: str, purpose: str,
                 input_schema: Optional[Dict] = None,
                 output_schema: Optional[Dict] = None,
                 database: str = "PostgreSQL"):
        super().__init__()
        
        self.endpoint_path = endpoint_path
        self.method = method.upper()
        self.purpose = purpose
        self.input_schema = input_schema or {}
        self.output_schema = output_schema or {}
        self.database = database
        
        self._build_sections()
    
    def _build_sections(self) -> None:
        """Build all prompt sections for API endpoint generation."""
        
        # Role Section
        role_content = f"""Senior Backend Developer with expertise in Node.js, Express.js, and {self.database}.
Specialized in building secure, scalable REST APIs with proper validation, error handling, and testing.
Experience with authentication, authorization, and API security best practices."""
        
        self.role = PromptSection("role", role_content)
        
        # Personality Section
        personality_content = f"""Temperature: {Temperature.DETERMINISTIC.value}
Style: Security-focused with comprehensive error handling
Tone: Systematic and thorough
Approach: Schema-first, then implementation
Quality: Production-ready with full test coverage"""
        
        self.personality = PromptSection("personality", personality_content)
        
        # Request Section
        input_section = ""
        if self.input_schema:
            input_section = f"\nInput Schema:\n```json\n{json.dumps(self.input_schema, indent=2)}\n```"
        
        output_section = ""
        if self.output_schema:
            output_section = f"\nOutput Schema:\n```json\n{json.dumps(self.output_schema, indent=2)}\n```"
        
        request_content = f"""Create a {self.method} API endpoint at `{self.endpoint_path}` that {self.purpose}.

Requirements:
1. Express.js route handler with TypeScript
2. Input validation using Joi or Zod schemas
3. Proper HTTP status codes and error responses
4. {self.database} integration with query optimization
5. Authentication and authorization middleware
6. Rate limiting and security headers
7. Comprehensive logging and monitoring{input_section}{output_section}"""
        
        self.request = PromptSection("request", request_content)
        
        # Format Section
        format_content = """1. **API Schema** (input/output validation schemas)
2. **Route Handler** (main endpoint implementation)
3. **Middleware** (authentication, validation, error handling)
4. **Database Layer** (queries and data access)
5. **Error Responses** (standardized error format)
6. **Unit Tests** (request/response testing)
7. **Integration Tests** (end-to-end API testing)

Code blocks: Use TypeScript syntax highlighting
Documentation: Include OpenAPI/Swagger documentation
Security: Highlight security considerations"""
        
        self.format = PromptSection("format", format_content)
        
        # Constraints Section
        constraints_content = f"""Technical:
- Node.js 18+ with Express.js and TypeScript
- {self.database} with connection pooling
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
- Connection pooling for database efficiency"""
        
        self.constraints = PromptSection("constraints", constraints_content)
        
        # Evals Section
        evals_content = f"""Functionality:
- [ ] Endpoint responds to {self.method} requests correctly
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
- [ ] OpenAPI documentation is accurate"""
        
        self.evals = PromptSection("evals", evals_content)


class HookPrompt(BasePrompt):
    """Template for React custom hook generation prompts."""
    
    def __init__(self, hook_name: str, purpose: str, 
                 dependencies: Optional[List[str]] = None,
                 returns: Optional[str] = None):
        super().__init__()
        
        self.hook_name = hook_name if hook_name.startswith('use') else f'use{hook_name}'
        self.purpose = purpose
        self.dependencies = dependencies or []
        self.returns = returns
        
        self._build_sections()
    
    def _build_sections(self) -> None:
        """Build all prompt sections for custom hook generation."""
        
        # Role Section
        role_content = """Senior React Developer specialized in custom hooks and state management patterns.
Expert in React hooks ecosystem, performance optimization, and reusable logic extraction.
Focused on creating maintainable, testable, and well-documented custom hooks."""
        
        self.role = PromptSection("role", role_content)
        
        # Personality Section
        personality_content = f"""Temperature: {Temperature.BALANCED.value}
Style: Hook-focused with reusability emphasis
Tone: Clear and educational
Approach: Pattern-based implementation
Quality: Robust with comprehensive error handling"""
        
        self.personality = PromptSection("personality", personality_content)
        
        # Request Section
        deps_section = ""
        if self.dependencies:
            deps_list = "\n".join([f"- {dep}" for dep in self.dependencies])
            deps_section = f"\nDependencies:\n{deps_list}"
        
        returns_section = ""
        if self.returns:
            returns_section = f"\nReturns: {self.returns}"
        
        request_content = f"""Create a React custom hook called `{self.hook_name}` that {self.purpose}.

Requirements:
1. Follow React hooks best practices and rules
2. Include TypeScript interfaces for parameters and return values
3. Implement proper cleanup and effect dependencies
4. Handle loading states and error conditions
5. Optimize for performance with memoization where needed
6. Include comprehensive JSDoc documentation{deps_section}{returns_section}"""
        
        self.request = PromptSection("request", request_content)
        
        # Format Section
        format_content = """1. **Hook Interface** (TypeScript types for params and return)
2. **Hook Implementation** (main hook logic with comments)
3. **Usage Examples** (multiple use cases and scenarios)
4. **Unit Tests** (comprehensive test suite with React Testing Library)
5. **Performance Notes** (optimization considerations and best practices)

Code blocks: Use TypeScript with React syntax highlighting
Comments: Include detailed JSDoc and inline comments
Dependencies: Clearly show all React and external dependencies"""
        
        self.format = PromptSection("format", format_content)
        
        # Constraints Section
        constraints_content = """Technical:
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
- Verify cleanup and unmounting behavior"""
        
        self.constraints = PromptSection("constraints", constraints_content)
        
        # Evals Section
        evals_content = f"""Functionality:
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

Performance:
- [ ] No unnecessary re-renders caused by hook
- [ ] Expensive operations properly memoized
- [ ] Dependencies optimized for minimal updates
- [ ] Memory usage reasonable during testing"""
        
        self.evals = PromptSection("evals", evals_content)


class DebugPrompt(BasePrompt):
    """Template for debugging assistance prompts."""
    
    def __init__(self, error_type: str, error_message: str, 
                 context: Optional[str] = None, 
                 expected_behavior: Optional[str] = None):
        super().__init__()
        
        self.error_type = error_type
        self.error_message = error_message
        self.context = context
        self.expected_behavior = expected_behavior
        
        self._build_sections()
    
    def _build_sections(self) -> None:
        """Build all prompt sections for debugging assistance."""
        
        # Role Section
        role_content = """Senior Software Engineer and Debug Specialist with extensive experience in troubleshooting complex issues.
Expert in root cause analysis, systematic debugging approaches, and code quality improvement.
Specialized in React, TypeScript, Node.js debugging and performance optimization."""
        
        self.role = PromptSection("role", role_content)
        
        # Personality Section
        personality_content = f"""Temperature: {Temperature.DETERMINISTIC.value}
Style: Systematic and methodical debugging approach
Tone: Clear explanations with step-by-step solutions
Approach: Root cause analysis first, then targeted fixes
Quality: Comprehensive solution with prevention strategies"""
        
        self.personality = PromptSection("personality", personality_content)
        
        # Request Section
        context_section = ""
        if self.context:
            context_section = f"\nContext:\n{self.context}"
        
        expected_section = ""
        if self.expected_behavior:
            expected_section = f"\nExpected Behavior:\n{self.expected_behavior}"
        
        request_content = f"""Debug this {self.error_type} error and provide a comprehensive solution:

Error Details:
{self.error_message}{context_section}{expected_section}

Please provide:
1. Root cause analysis of the error
2. Step-by-step debugging approach
3. Targeted fix with explanation
4. Prevention strategies for the future
5. Testing approach to verify the fix"""
        
        self.request = PromptSection("request", request_content)
        
        # Format Section
        format_content = """1. **Error Analysis** (root cause identification and explanation)
2. **Debugging Steps** (systematic approach to isolate the issue)
3. **Solution Implementation** (targeted fix with code changes)
4. **Verification Plan** (how to test the fix thoroughly)
5. **Prevention Strategy** (avoiding similar issues in the future)

Code blocks: Show before/after code with clear highlighting
Explanations: Step-by-step reasoning for each solution part
Testing: Include specific test cases to verify the fix"""
        
        self.format = PromptSection("format", format_content)
        
        # Constraints Section
        constraints_content = """Fix Requirements:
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
- Document any breaking changes clearly"""
        
        self.constraints = PromptSection("constraints", constraints_content)
        
        # Evals Section
        evals_content = f"""Fix Validation:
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
- [ ] Manual testing confirms fix in browser/app"""
        
        self.evals = PromptSection("evals", evals_content)


class JSONPrompt:
    """Template for JSON-structured prompts with schema validation."""
    
    def __init__(self, task_type: str, description: str, 
                 role: str = "Senior Developer",
                 requirements: Optional[List[str]] = None,
                 output_structure: Optional[str] = None,
                 constraints: Optional[Dict] = None):
        
        self.task_type = task_type
        self.description = description
        self.role = role
        self.requirements = requirements or []
        self.output_structure = output_structure or "standard_package"
        self.constraints = constraints or {}
        
        self.json_structure = self._build_json_structure()
    
    def _build_json_structure(self) -> Dict:
        """Build complete JSON prompt structure."""
        
        structure = {
            "role": self.role,
            "task": {
                "type": self.task_type,
                "description": self.description,
                "requirements": self.requirements,
                "priority": "high"
            },
            "output_format": {
                "structure": self.output_structure,
                "include": ["implementation", "tests", "documentation"],
                "code_style": "typescript_strict",
                "documentation": True
            },
            "technical_constraints": {
                "framework": self.constraints.get("framework", "React"),
                "version": self.constraints.get("version", "18+"),
                "max_file_size": self.constraints.get("max_lines", "300_lines"),
                "performance_target": self.constraints.get("performance", "optimized"),
                "compatibility": self.constraints.get("compatibility", "modern_browsers")
            },
            "quality_standards": {
                "typescript_strict": True,
                "test_coverage_min": self.constraints.get("test_coverage", 90),
                "accessibility_level": "WCAG_2.1_AA",
                "security_scan": True,
                "code_review_ready": True
            },
            "response_validation": {
                "schema_compliance": True,
                "executable_code": True,
                "integration_ready": True,
                "error_handling": "comprehensive"
            }
        }
        
        return structure
    
    def render(self) -> str:
        """Render JSON prompt as formatted string."""
        return json.dumps(self.json_structure, indent=2)
    
    def save_template(self, filename: str) -> None:
        """Save JSON prompt template to file."""
        with open(filename, 'w') as f:
            f.write(self.render())
    
    @classmethod
    def create_component_prompt(cls, component_name: str, purpose: str, 
                               props: Optional[List[str]] = None) -> 'JSONPrompt':
        """Create JSON prompt for React component generation."""
        
        role = f"Senior React Developer with 8+ years of experience in React, TypeScript, and modern web development"
        
        requirements = [
            f"Create reusable {component_name} component that {purpose}",
            "TypeScript interfaces for all props and state",
            "Proper error boundaries and loading states", 
            "Accessibility features (ARIA labels, keyboard navigation)",
            "Responsive design for mobile and desktop",
            "Comprehensive error handling"
        ]
        
        if props:
            requirements.extend([f"Support for {prop} prop" for prop in props])
        
        constraints = {
            "framework": "React",
            "version": "18+",
            "max_lines": 300,
            "performance": "render_under_16ms",
            "test_coverage": 95
        }
        
        return cls(
            task_type="component_creation",
            description=f"Create a reusable {component_name} component that {purpose}",
            role=role,
            requirements=requirements,
            output_structure="component_package",
            constraints=constraints
        )
    
    @classmethod 
    def create_api_prompt(cls, endpoint: str, method: str, purpose: str) -> 'JSONPrompt':
        """Create JSON prompt for API endpoint generation."""
        
        role = "Senior Backend Developer with 10+ years of experience in Node.js, Express, and PostgreSQL"
        
        requirements = [
            f"Create {method} API endpoint at {endpoint} that {purpose}",
            "Input validation and sanitization",
            "JWT authentication middleware",
            "Role-based authorization",
            "Rate limiting (100 req/min)",
            "Structured error responses",
            "OpenAPI documentation"
        ]
        
        constraints = {
            "framework": "Express.js",
            "version": "4.18+",
            "database": "PostgreSQL",
            "performance": "sub_200ms_response",
            "test_coverage": 90
        }
        
        return cls(
            task_type="api_endpoint", 
            description=f"Create {method} API endpoint at {endpoint} that {purpose}",
            role=role,
            requirements=requirements,
            output_structure="api_package",
            constraints=constraints
        )
    
    @classmethod
    def create_database_prompt(cls, schema_name: str, purpose: str) -> 'JSONPrompt':
        """Create JSON prompt for database schema design."""
        
        role = "Senior Database Architect with 12+ years of experience in PostgreSQL, MongoDB, and distributed systems"
        
        requirements = [
            f"Design {schema_name} database schema for {purpose}",
            "Normalized table structure (3NF minimum)",
            "Proper indexing strategy for performance",
            "Foreign key constraints and relationships",
            "Audit trails for data changes",
            "Migration scripts for deployment"
        ]
        
        constraints = {
            "database": "PostgreSQL",
            "version": "14+",
            "scalability": "10k_concurrent_users",
            "performance": "sub_100ms_queries",
            "test_coverage": 85
        }
        
        return cls(
            task_type="schema_design",
            description=f"Design scalable {schema_name} database schema for {purpose}",
            role=role,
            requirements=requirements,
            output_structure="database_package", 
            constraints=constraints
        )


class PromptGenerator:
    """Main generator class for creating structured AI prompts."""
    
    def __init__(self):
        self.templates = {
            PromptType.COMPONENT: ComponentPrompt,
            PromptType.API: APIPrompt,
            PromptType.HOOK: HookPrompt,
            PromptType.DEBUG: DebugPrompt,
            PromptType.JSON: JSONPrompt,
        }
    
    def generate_component_prompt(self, name: str, purpose: str, 
                                props: Optional[List[str]] = None, 
                                framework: str = "React") -> ComponentPrompt:
        """Generate a React component prompt template."""
        return ComponentPrompt(name, purpose, props, framework)
    
    def generate_api_prompt(self, path: str, method: str, purpose: str,
                           input_schema: Optional[Dict] = None,
                           output_schema: Optional[Dict] = None) -> APIPrompt:
        """Generate an API endpoint prompt template."""
        return APIPrompt(path, method, purpose, input_schema, output_schema)
    
    def generate_hook_prompt(self, name: str, purpose: str,
                           dependencies: Optional[List[str]] = None) -> HookPrompt:
        """Generate a custom React hook prompt template."""
        return HookPrompt(name, purpose, dependencies)
    
    def generate_debug_prompt(self, error_type: str, error_message: str,
                            context: Optional[str] = None) -> DebugPrompt:
        """Generate a debugging assistance prompt template."""
        return DebugPrompt(error_type, error_message, context)
    
    def generate_json_prompt(self, task_type: str, description: str,
                           role: Optional[str] = None,
                           constraints: Optional[Dict] = None) -> JSONPrompt:
        """Generate a JSON-structured prompt template."""
        return JSONPrompt(task_type, description, role or "Senior Developer", constraints=constraints)
    
    def generate_json_component_prompt(self, name: str, purpose: str,
                                     props: Optional[List[str]] = None) -> JSONPrompt:
        """Generate a JSON prompt for React component generation."""
        return JSONPrompt.create_component_prompt(name, purpose, props)
    
    def generate_json_api_prompt(self, endpoint: str, method: str, purpose: str) -> JSONPrompt:
        """Generate a JSON prompt for API endpoint generation."""
        return JSONPrompt.create_api_prompt(endpoint, method, purpose)
    
    def save_all_templates(self, directory: str = "./prompt-templates") -> None:
        """Save all template examples to files."""
        import os
        os.makedirs(directory, exist_ok=True)
        
        # Component template example
        component = self.generate_component_prompt(
            "UserProfileCard", 
            "displays user information with avatar, name, email, and status",
            ["user", "onEdit", "onDelete", "isLoading"]
        )
        component.save_template(f"{directory}/react-component-template.md")
        
        # API template example
        api = self.generate_api_prompt(
            "/api/users/{id}",
            "PUT",
            "updates user profile information",
            {"name": "string", "email": "string", "role": "string"},
            {"id": "string", "name": "string", "email": "string", "updatedAt": "string"}
        )
        api.save_template(f"{directory}/api-endpoint-template.md")
        
        # Hook template example
        hook = self.generate_hook_prompt(
            "useApiData",
            "fetches and manages data from API endpoints with loading and error states",
            ["axios", "react"]
        )
        hook.save_template(f"{directory}/react-hook-template.md")
        
        # Debug template example
        debug = self.generate_debug_prompt(
            "TypeScript compilation",
            "Property 'user' does not exist on type 'Props'",
            "React component UserCard in TypeScript project"
        )
        debug.save_template(f"{directory}/debug-template.md")
        
        print(f"All templates saved to {directory}/")


# Example usage and CLI interface
if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Generate AI prompt templates")
    parser.add_argument("type", choices=["component", "api", "hook", "debug", "all"])
    parser.add_argument("--name", help="Name of the component/hook/endpoint")
    parser.add_argument("--purpose", help="Purpose description")
    parser.add_argument("--output", help="Output file path")
    
    args = parser.parse_args()
    
    generator = PromptGenerator()
    
    if args.type == "all":
        generator.save_all_templates()
    elif args.type == "component" and args.name and args.purpose:
        prompt = generator.generate_component_prompt(args.name, args.purpose)
        if args.output:
            prompt.save_template(args.output)
        else:
            print(prompt.render())
    elif args.type == "api" and args.name and args.purpose:
        method, path = args.name.split(" ", 1) if " " in args.name else ("GET", args.name)
        prompt = generator.generate_api_prompt(path, method, args.purpose)
        if args.output:
            prompt.save_template(args.output)
        else:
            print(prompt.render())
    elif args.type == "hook" and args.name and args.purpose:
        prompt = generator.generate_hook_prompt(args.name, args.purpose)
        if args.output:
            prompt.save_template(args.output)
        else:
            print(prompt.render())
    else:
        print("Please provide --name and --purpose for the selected type")
        parser.print_help()