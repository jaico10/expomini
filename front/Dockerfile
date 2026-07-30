FROM node:20-alpine

WORKDIR /app

# Install dependencies first (leverage build cache)
COPY package*.json ./
RUN npm install

# Copy application files
COPY . .

# Expose port
EXPOSE 5173

# Start development server binding to 0.0.0.0
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
