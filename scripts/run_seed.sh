#!/bin/bash

# Script to seed the database with sample data

echo "Seeding database with sample data..."

# Run the seed script in the backend container
docker-compose exec backend python app/scripts/seed_data.py

echo "Database seeding completed!"