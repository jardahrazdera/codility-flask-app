from flask import Flask, request, Response

app = Flask(__name__)

# Global banner storage
banner = None


@app.route("/echo")
def echo():
    """
    GET /echo endpoint - echoes back the message parameter
    Returns 406 if no message parameter or additional parameters present
    """
    # Get all query parameters
    args = request.args.to_dict()
    
    # Check if message parameter exists
    if 'message' not in args:
        return Response("406 NOT ACCEPTABLE", status=406)
    
    # Check if there are additional parameters (more than just 'message')
    if len(args) > 1:
        return Response("406 NOT ACCEPTABLE", status=406)
    
    # Get the message
    message = args['message']
    
    # Create response
    response = Response(message, status=200, mimetype='text/html')
    
    # Add banner header if set
    if banner is not None:
        response.headers['banner'] = banner
    
    return response


@app.route("/set_banner", methods=["POST"])
def set_banner():
    """
    POST /set_banner endpoint - sets the banner for future /echo responses
    Requires admin-auth header with PIN 1234
    Returns 403 if authentication fails
    Returns 405 if wrong request method
    """
    global banner
    
    # Check authentication
    admin_auth = request.headers.get('admin-auth')
    
    if admin_auth != '1234':
        return Response("403 FORBIDDEN", status=403)
    
    # Get banner from POST body
    # Content-Type should be application/x-www-form-urlencoded
    new_banner = request.form.get('banner')
    
    if new_banner is None:
        return Response("", status=200)
    
    # Set the banner
    banner = new_banner
    
    return Response("", status=200)


# Error handlers for method not allowed
@app.route("/echo", methods=["POST", "PUT", "DELETE", "PATCH"])
def echo_method_not_allowed():
    return Response("405 METHOD NOT ALLOWED", status=405)


@app.route("/set_banner", methods=["GET", "PUT", "DELETE", "PATCH"])
def set_banner_method_not_allowed():
    return Response("405 METHOD NOT ALLOWED", status=405)


if __name__ == '__main__':
    # Do not change the ip nor the port that is used for the app
    app.run(host='127.0.0.1', port=8080)