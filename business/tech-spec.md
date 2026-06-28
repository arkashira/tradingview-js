# Tech Spec
## Stack
* Language: JavaScript (Node.js 18.x)
* Framework: Express.js 4.x
* Runtime: Node.js with Docker support for containerization
* Dependencies:
	+ `axios` for API requests to TradingView
	+ `mongodb` for data storage
	+ `jsonwebtoken` for authentication

## Hosting
* Primary platform: AWS (free tier)
* Specific services:
	+ AWS Lambda for serverless API hosting
	+ AWS API Gateway for API management
	+ AWS DynamoDB for data storage (alternative to MongoDB)
* Secondary platform: Heroku (free tier) for easy deployment and testing

## Data Model
* **Users** collection:
	+ `id` (primary key, string)
	+ `username` (string)
	+ `email` (string)
	+ `password` (hashed string)
	+ `tradingview_token` (string)
* **TradingView Symbols** collection:
	+ `id` (primary key, string)
	+ `symbol` (string)
	+ `exchange` (string)
	+ `type` (string, e.g., stock, forex, crypto)
* **Charts** collection:
	+ `id` (primary key, string)
	+ `symbol_id` (foreign key referencing TradingView Symbols)
	+ `chart_type` (string, e.g., line, candlestick)
	+ `interval` (string, e.g., 1m, 5m, 1h)

## API Surface
### Authentication
* `POST /login` - Authenticate user and return JSON Web Token (JWT)
	+ Request body: `username`, `password`
	+ Response: `token` (JWT)
* `POST /register` - Register new user
	+ Request body: `username`, `email`, `password`
	+ Response: `token` (JWT)

### TradingView API
* `GET /symbols` - Retrieve list of available TradingView symbols
	+ Response: array of `symbol` objects
* `GET /symbols/:symbol` - Retrieve specific TradingView symbol
	+ Response: `symbol` object
* `GET /charts` - Retrieve list of charts for a symbol
	+ Request query: `symbol`
	+ Response: array of `chart` objects
* `GET /charts/:chart_id` - Retrieve specific chart
	+ Response: `chart` object
* `POST /charts` - Create new chart
	+ Request body: `symbol_id`, `chart_type`, `interval`
	+ Response: `chart` object

### Data
* `GET /data` - Retrieve historical data for a symbol
	+ Request query: `symbol`, `interval`
	+ Response: array of `data` objects
* `GET /data/:data_id` - Retrieve specific data point
	+ Response: `data` object

## Security Model
* Authentication: JSON Web Tokens (JWT) with HS256 signature
* Authorization: Role-based access control (RBAC) with three roles: admin, user, guest
* Secrets management: AWS Secrets Manager for storing sensitive data (e.g., TradingView API keys)
* IAM: AWS IAM for managing access to AWS resources

## Observability
* Logging: AWS CloudWatch Logs for logging API requests and errors
* Metrics: AWS CloudWatch Metrics for monitoring API performance and usage
* Tracing: AWS X-Ray for tracing API requests and identifying performance bottlenecks

## Build/CI
* Build tool: npm with Docker support
* CI/CD pipeline: GitHub Actions for automating testing, building, and deployment
* Testing framework: Jest with Supertest for API testing
* Code quality: ESLint with Prettier for code formatting and linting