# Install all dependencies
pip install -r requirements.txt

# Set up the database
python -c "from agentic import init_db; init_db()"

echo "Setup complete! Now you can run the application."