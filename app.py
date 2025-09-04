from flask import Flask, render_template_string, make_response

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>My First Portal</title>
    <style>
        body {
            margin: 0;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f0f4f8;
            color: #333;
        }

        .header {
            background-color: #004d66;
            color: white;
            padding: 20px 40px;
            font-size: 24px;
            font-weight: bold;
        }

        .container {
            display: flex;
            min-height: 100vh;
        }

        .sidebar {
            width: 220px;
            background-color: #e6f2f3;
            padding: 30px 20px;
        }

        .sidebar h3 {
            font-size: 18px;
            margin-bottom: 20px;
            color: #004d66;
        }

        .sidebar a {
            display: block;
            margin-bottom: 12px;
            text-decoration: none;
            color: #004d66;
            font-weight: 500;
        }

        .sidebar a:hover {
            text-decoration: underline;
        }

        .main {
            flex: 1;
            padding: 40px;
        }

        .card {
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.05);
            max-width: 700px;
        }

        .card h2 {
            margin-top: 0;
            color: #004d66;
        }

        .info p {
            margin: 10px 0;
            font-size: 16px;
        }

        .info p strong {
            color: #333;
        }

        @media (max-width: 768px) {
            .container {
                flex-direction: column;
            }

            .sidebar {
                width: 100%;
                padding: 20px;
            }

            .main {
                padding: 20px;
            }
        }
    </style>
</head>
<body>

    <div class="header">My First Portal</div>

    <div class="container">
        <div class="sidebar">
            <h3>Navigation</h3>
            <a href="#">Dashboard</a>
            <a href="#">Appointments</a>
            <a href="#">Medications</a>
            <a href="#">Test Results</a>
            <a href="#">Messages</a>
        </div>
        <div class="main">
            <div class="card">
                <h2>Patient Summary</h2>
                <div class="info">
                    <p><strong>Name:</strong> Jane Doe</p>
                    <p><strong>Date of Birth:</strong> July 15, 1990</p>
                    <p><strong>Condition:</strong> Type 2 Diabetes</p>
                    <p><strong>Medications:</strong> Metformin</p>
                    <p><strong>Last Visit:</strong> August 1, 2025</p>
                </div>
            </div>
        </div>
    </div>

</body>
</html>
"""

@app.route('/')
def home():
    response = make_response(render_template_string(HTML_TEMPLATE))
    #response.headers['X-Frame-Options'] = 'DENY'
    response.headers['Content-Security-Policy'] = "frame-ancestors https://mcp-workflow-integration-container-og5rfrvg7q-uc.a.run.app https://mcp-wic-app-editor-new-og5rfrvg7q-uc.a.run.app https://vs-mcp-workflow-integration-container-og5rfrvg7q-uc.a.run.app *.mayo.edu *.epichosted.com *.mcp.org"   
    return response

if __name__ == '__main__':
    app.run(debug=True, port=5000)
