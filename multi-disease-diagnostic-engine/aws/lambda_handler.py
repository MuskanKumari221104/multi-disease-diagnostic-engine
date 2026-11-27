"""API Gateway Lambda adapter example; install mangum for Lambda packaging."""
from mangum import Mangum
from api.main import app
handler = Mangum(app)
