# AI Usage Notes

## AI-Generated Components

The following parts were initially generated with assistance from ChatGPT:

- FastAPI project structure
- Endpoint templates for expense operations
- Pydantic model template
- JSON file storage helper functions
- Initial pytest test examples
- README and documentation drafts

## Modifications and Validation Performed by Me

I reviewed, tested, and modified the generated code before submission:

- Added duplicate expense ID validation in the POST endpoint.
- Added error handling for deleting non-existent expenses.
- Verified all API endpoints using FastAPI Swagger UI.
- Tested JSON file persistence across server restarts.
- Updated endpoint responses and improved code readability.
- Added additional test cases for expense creation and deletion.
- Updated README with endpoint documentation, example request/response, and project structure.
- Verified that all tests pass successfully using pytest.

## AI Suggestions Not Used

The following suggestions were intentionally not used:

- SQLAlchemy and SQLite database integration, because the assignment explicitly allows local JSON storage and does not require a database.
- Docker containerization, because OpenAPI/Swagger documentation was chosen as the optional bonus feature.
- Additional search and reporting features that were outside the assignment scope.

## Summary

AI was used as a development assistant to generate an initial project structure and boilerplate code. All generated code was reviewed, tested, validated, and modified as needed before submission.