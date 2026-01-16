# Component Tests

This directory contains tests for the Blog App frontend components.

## Test Framework

- **Vitest**: Fast unit test framework
- **React Testing Library**: Component testing utilities
- **happy-dom**: Lightweight DOM implementation for tests

## Test Structure

### Test Files

- `Home.test.tsx` - Tests for home/landing page (6 tests)
- `Navbar.test.tsx` - Tests for navigation component (8 tests)

**Total: 14 tests**

### Utility Files

- `setup.ts` - Test environment setup and global configuration
- `test-utils.tsx` - Custom render function with AuthProvider and BrowserRouter
- `mocks.ts` - React Router DOM mocks to prevent navigation errors

## Running Tests

```bash
# Run all tests
npm test

# Run tests in watch mode
npm test -- --watch

# Run tests with UI
npm run test:ui

# Generate coverage report
npm run coverage
```

## Test Coverage

The test suite covers:

### Home Component (6 tests)
- ✅ Welcome heading rendering
- ✅ Hero subtitle display
- ✅ Browse Posts button link
- ✅ Get Started button link
- ✅ Feature cards rendering
- ✅ Feature descriptions display

### Navbar Component (8 tests)
- ✅ Logo rendering
- ✅ Posts link display
- ✅ Login and Sign Up links (unauthenticated state)
- ✅ Create Post link (authenticated state)
- ✅ Admin Dashboard link (admin role)
- ✅ Username display (authenticated state)
- ✅ Logout button (authenticated state)
- ✅ Admin link visibility control

## Writing New Tests

To add tests for a new component:

1. Create a new file: `ComponentName.test.tsx`
2. Import utilities from `./test-utils`
3. Follow the existing test patterns

Example:

```typescript
import { describe, it, expect } from 'vitest';
import { render, screen } from './test-utils';
import YourComponent from '../components/YourComponent';

describe('YourComponent', () => {
  it('renders correctly', () => {
    render(<YourComponent />);
    expect(screen.getByText('Expected Text')).toBeInTheDocument();
  });
});
```

## Best Practices

- Use semantic queries (`getByRole`, `getByText`) over `getByTestId`
- Test user-visible behavior and content
- Clear localStorage between tests with `beforeEach` when testing authentication
- Test both authenticated and unauthenticated states for navigation components
