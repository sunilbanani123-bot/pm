# Database Schema for Kanban MVP

## Overview

The database uses SQLite for local storage as specified in the technical requirements. The schema is designed to support multiple users (for future expansion) while keeping the MVP simple with one Kanban board per user.

## Schema Design

### Tables

#### `users`
- `id` INTEGER PRIMARY KEY AUTOINCREMENT
- `username` TEXT UNIQUE NOT NULL
- `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP

#### `boards`
- `id` INTEGER PRIMARY KEY AUTOINCREMENT
- `user_id` INTEGER NOT NULL (FOREIGN KEY to users.id)
- `board_data` TEXT NOT NULL (JSON string containing the full Kanban board)
- `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP
- `updated_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP

### Constraints
- Each user can have only one board (enforced by UNIQUE constraint on user_id)
- Board data is stored as JSON to maintain flexibility
- Foreign key ensures referential integrity

## JSON Schema for Board Data

The `board_data` field contains a JSON object with this structure:

```json
{
  "columns": [
    {
      "id": "string",
      "title": "string",
      "cardIds": ["string", "string", ...]
    }
  ],
  "cards": {
    "card_id_1": {
      "id": "string",
      "title": "string",
      "details": "string"
    },
    "card_id_2": {
      ...
    }
  }
}
```

## Migration Strategy

Since this is the initial schema, no migrations are needed. The database will be created automatically when the application starts if it doesn't exist.

## Future Considerations

- For multiple boards per user: Add a `name` field to boards table
- For board sharing: Add a `permissions` table
- For audit logging: Add a `board_history` table

## Implementation Notes

- Uses SQLite's built-in JSON support for querying
- Board data is stored as TEXT to ensure compatibility
- Timestamps use SQLite's CURRENT_TIMESTAMP for simplicity
- Foreign key constraints ensure data integrity