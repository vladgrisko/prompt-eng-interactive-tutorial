#!/bin/bash
# AI Quality Gates - Automated validation for AI-generated code
# Usage: ./quality_gates.sh [component_name] [--strict]

set -e  # Exit on any error

# Configuration
STRICT_MODE=false
COMPONENT_NAME=""
PROJECT_ROOT=$(pwd)
TIMESTAMP=$(date +%Y%m%d-%H%M%S)
LOG_FILE=".ai-quality-gates-${TIMESTAMP}.log"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Parse command line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --strict)
            STRICT_MODE=true
            shift
            ;;
        --help)
            echo "AI Quality Gates - Automated validation for AI-generated code"
            echo ""
            echo "Usage: $0 [component_name] [--strict]"
            echo ""
            echo "Options:"
            echo "  --strict    Enable strict mode (treat warnings as errors)"
            echo "  --help      Show this help message"
            echo ""
            echo "Examples:"
            echo "  $0                    # Run all quality gates"
            echo "  $0 UserCard          # Focus on UserCard component"
            echo "  $0 --strict          # Run in strict mode"
            exit 0
            ;;
        *)
            COMPONENT_NAME="$1"
            shift
            ;;
    esac
done

# Logging functions
log_info() {
    echo -e "${BLUE}ℹ️  $1${NC}" | tee -a "$LOG_FILE"
}

log_success() {
    echo -e "${GREEN}✅ $1${NC}" | tee -a "$LOG_FILE"
}

log_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}" | tee -a "$LOG_FILE"
}

log_error() {
    echo -e "${RED}❌ $1${NC}" | tee -a "$LOG_FILE"
}

log_header() {
    echo -e "\n${BLUE}$1${NC}" | tee -a "$LOG_FILE"
    echo -e "${BLUE}$(printf '=%.0s' {1..50})${NC}" | tee -a "$LOG_FILE"
}

# Gate execution tracking
GATES_PASSED=0
GATES_FAILED=0
GATE_RESULTS=()

execute_gate() {
    local gate_name="$1"
    local gate_command="$2"
    local gate_description="$3"
    local allow_warnings="${4:-false}"
    
    log_info "Running: $gate_description"
    
    local start_time=$(date +%s)
    local output_file="/tmp/gate_${gate_name}_${TIMESTAMP}.out"
    
    if eval "$gate_command" > "$output_file" 2>&1; then
        local end_time=$(date +%s)
        local duration=$((end_time - start_time))
        
        # Check for warnings if in strict mode
        if [[ "$STRICT_MODE" == "true" && "$allow_warnings" == "false" ]]; then
            if grep -i -E "(warning|warn)" "$output_file" > /dev/null; then
                log_warning "$gate_description completed with warnings (treated as error in strict mode)"
                GATES_FAILED=$((GATES_FAILED + 1))
                GATE_RESULTS+=("❌ $gate_name: Failed (warnings in strict mode) - ${duration}s")
                cat "$output_file" | tail -10 | tee -a "$LOG_FILE"
                return 1
            fi
        fi
        
        log_success "$gate_description passed (${duration}s)"
        GATES_PASSED=$((GATES_PASSED + 1))
        GATE_RESULTS+=("✅ $gate_name: Passed - ${duration}s")
        return 0
    else
        local end_time=$(date +%s)
        local duration=$((end_time - start_time))
        log_error "$gate_description failed (${duration}s)"
        GATES_FAILED=$((GATES_FAILED + 1))
        GATE_RESULTS+=("❌ $gate_name: Failed - ${duration}s")
        
        # Show last 10 lines of error output
        echo "Error output:" | tee -a "$LOG_FILE"
        cat "$output_file" | tail -10 | tee -a "$LOG_FILE"
        return 1
    fi
}

# Individual quality gates

gate_typescript() {
    local focus_pattern="src/"
    if [[ -n "$COMPONENT_NAME" ]]; then
        focus_pattern="src/**/*${COMPONENT_NAME}*"
    fi
    
    execute_gate "typescript" "npx tsc --noEmit" "TypeScript compilation check"
}

gate_eslint() {
    local focus_pattern="src/"
    if [[ -n "$COMPONENT_NAME" ]]; then
        focus_pattern="src/**/*${COMPONENT_NAME}*"
    fi
    
    local eslint_cmd="npx eslint \"${focus_pattern}\" --max-warnings 0"
    if [[ "$STRICT_MODE" == "false" ]]; then
        eslint_cmd="npx eslint \"${focus_pattern}\""
    fi
    
    execute_gate "eslint" "$eslint_cmd" "ESLint code quality check"
}

gate_prettier() {
    local focus_pattern="src/"
    if [[ -n "$COMPONENT_NAME" ]]; then
        focus_pattern="src/**/*${COMPONENT_NAME}*"
    fi
    
    execute_gate "prettier" "npx prettier --check \"${focus_pattern}\"" "Prettier code formatting check"
}

gate_unit_tests() {
    local test_pattern=""
    if [[ -n "$COMPONENT_NAME" ]]; then
        test_pattern="--testPathPattern=${COMPONENT_NAME}"
    fi
    
    local test_cmd="npm test -- --watchAll=false --coverage --passWithNoTests $test_pattern"
    execute_gate "unit_tests" "$test_cmd" "Unit tests execution"
}

gate_build() {
    execute_gate "build" "npm run build" "Production build test"
}

gate_security_audit() {
    execute_gate "security" "npm audit --audit-level moderate" "Security vulnerability check" "true"
}

gate_bundle_size() {
    if [[ -f "package.json" ]] && command -v bundlesize > /dev/null; then
        execute_gate "bundle_size" "npx bundlesize" "Bundle size analysis"
    else
        log_warning "Skipping bundle size check (bundlesize not configured)"
    fi
}

gate_accessibility() {
    if [[ -n "$COMPONENT_NAME" ]] && command -v axe > /dev/null; then
        execute_gate "accessibility" "npx axe-core src/**/*${COMPONENT_NAME}*" "Accessibility compliance check"
    else
        log_warning "Skipping accessibility check (component not specified or axe not available)"
    fi
}

gate_dependency_check() {
    if command -v ncu > /dev/null; then
        execute_gate "dependencies" "npx ncu --errorLevel 2" "Dependency update check" "true"
    else
        log_warning "Skipping dependency check (npm-check-updates not available)"
    fi
}

gate_performance() {
    if [[ -f "lighthouse.config.js" ]] && command -v lighthouse > /dev/null; then
        execute_gate "performance" "lighthouse http://localhost:3000 --config-path=lighthouse.config.js --output=json --quiet" "Performance audit"
    else
        log_warning "Skipping performance check (Lighthouse not configured)"
    fi
}

# Pre-flight checks
preflight_checks() {
    log_header "Pre-flight Checks"
    
    # Check if we're in a Node.js project
    if [[ ! -f "package.json" ]]; then
        log_error "No package.json found. Are you in a Node.js project root?"
        exit 1
    fi
    
    # Check if node_modules exists
    if [[ ! -d "node_modules" ]]; then
        log_warning "node_modules not found. Running npm install..."
        npm install || {
            log_error "Failed to install dependencies"
            exit 1
        }
    fi
    
    # Check for required scripts
    local required_scripts=("test" "build")
    for script in "${required_scripts[@]}"; do
        if ! npm run "$script" --silent 2>/dev/null | grep -q "Missing script"; then
            continue
        else
            log_warning "Script '$script' not found in package.json"
        fi
    done
    
    log_success "Pre-flight checks completed"
}

# Main execution
main() {
    log_header "AI Quality Gates - Starting Validation"
    
    if [[ -n "$COMPONENT_NAME" ]]; then
        log_info "Focusing on component: $COMPONENT_NAME"
    fi
    
    if [[ "$STRICT_MODE" == "true" ]]; then
        log_info "Running in strict mode (warnings treated as errors)"
    fi
    
    # Pre-flight checks
    preflight_checks
    
    # Core quality gates
    log_header "Core Quality Gates"
    gate_typescript
    gate_eslint
    gate_prettier
    gate_unit_tests
    
    # Build and integration gates
    log_header "Build & Integration Gates"
    gate_build
    
    # Additional quality gates
    log_header "Additional Quality Gates"
    gate_security_audit
    gate_bundle_size
    
    # Optional gates (only if tools are available)
    log_header "Optional Quality Gates"
    gate_accessibility
    gate_dependency_check
    gate_performance
    
    # Summary
    log_header "Quality Gates Summary"
    
    for result in "${GATE_RESULTS[@]}"; do
        echo "$result" | tee -a "$LOG_FILE"
    done
    
    echo "" | tee -a "$LOG_FILE"
    
    if [[ $GATES_FAILED -eq 0 ]]; then
        log_success "All quality gates passed! ($GATES_PASSED/$((GATES_PASSED + GATES_FAILED)))"
        log_info "Log saved to: $LOG_FILE"
        exit 0
    else
        log_error "Some quality gates failed. ($GATES_PASSED passed, $GATES_FAILED failed)"
        log_info "Log saved to: $LOG_FILE"
        
        if [[ "$STRICT_MODE" == "true" ]]; then
            log_error "Fix all issues before proceeding (strict mode)"
            exit 1
        else
            log_warning "Review failed gates and fix critical issues"
            exit 1
        fi
    fi
}

# Utility functions for CI/CD integration
generate_ci_config() {
    cat << 'EOF' > .github/workflows/ai-quality-gates.yml
name: AI Quality Gates

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  quality-gates:
    runs-on: ubuntu-latest
    
    strategy:
      matrix:
        node-version: [18.x, 20.x]
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Use Node.js ${{ matrix.node-version }}
      uses: actions/setup-node@v3
      with:
        node-version: ${{ matrix.node-version }}
        cache: 'npm'
    
    - name: Install dependencies
      run: npm ci
    
    - name: Run AI Quality Gates
      run: ./quality_gates.sh --strict
    
    - name: Upload quality gate results
      uses: actions/upload-artifact@v3
      if: always()
      with:
        name: quality-gate-results
        path: .ai-quality-gates-*.log
EOF
    
    log_success "GitHub Actions workflow generated: .github/workflows/ai-quality-gates.yml"
}

# Help for specific gates
show_gate_help() {
    cat << EOF
AI Quality Gates Help

Available Gates:
================

Core Gates (Always Run):
  typescript  - TypeScript compilation check
  eslint      - Code quality and style check
  prettier    - Code formatting check
  unit_tests  - Unit test execution with coverage
  build       - Production build verification

Security Gates:
  security    - npm audit for vulnerabilities

Performance Gates:
  bundle_size - Bundle size analysis
  performance - Lighthouse performance audit

Accessibility Gates:
  accessibility - axe-core accessibility check

Maintenance Gates:
  dependencies - Dependency update check

Configuration:
=============

Create .ai-quality-gates.config.js for custom settings:

module.exports = {
  gates: {
    typescript: { enabled: true, strict: true },
    eslint: { enabled: true, maxWarnings: 0 },
    prettier: { enabled: true },
    tests: { enabled: true, coverage: 90 },
    build: { enabled: true },
    security: { enabled: true, auditLevel: 'moderate' },
    bundleSize: { enabled: false }, // requires bundlesize config
    accessibility: { enabled: false }, // requires component focus
    performance: { enabled: false } // requires lighthouse config
  },
  focus: {
    component: null, // focus on specific component
    strict: false    // treat warnings as errors
  }
};

EOF
}

# Handle special commands
case "${1:-}" in
    --init)
        generate_ci_config
        exit 0
        ;;
    --help-gates)
        show_gate_help
        exit 0
        ;;
esac

# Run main function
main "$@"