---
name: php-secure-patterns
description: Build server-side PHP applications with safe input, output, authentication and database patterns.
---

# PHP Secure Patterns

## Activation
Use for PHP routes, forms, sessions, authentication, authorization or backend APIs.

## Method
1. Identify trust boundaries, entry points and existing framework/runtime conventions.
2. Validate inputs server-side and preserve original values for safe correction.
3. Escape output according to context: HTML, attribute, URL or JavaScript.
4. Use prepared statements or the framework's parameter binding; never concatenate SQL values.
5. Use password_hash/password_verify or framework primitives. Require CSRF tokens for state-changing actions.
6. Configure secure cookies and session regeneration where applicable.
7. Keep secrets outside source control and web roots.

## Verification
Exercise invalid input, authorization failures, CSRF rejection and SQL error paths. Test with the project's PHP runtime
and database when available.

