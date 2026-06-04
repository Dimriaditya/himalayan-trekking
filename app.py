from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Adventure Trails Tourism</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: Arial, sans-serif;
        }

        body {
            background: #f5f7fa;
            color: #333;
            line-height: 1.6;
        }

        header {
            background: #0f4c81;
            color: white;
            text-align: center;
            padding: 60px 20px;
        }

        header h1 {
            font-size: 2.5rem;
            margin-bottom: 10px;
        }

        header p {
            max-width: 700px;
            margin: auto;
        }

        .container {
            width: 90%;
            max-width: 1100px;
            margin: auto;
            padding: 40px 0;
        }

        .section-title {
            text-align: center;
            margin-bottom: 30px;
            color: #0f4c81;
        }

        .services {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
        }

        .card {
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }

        .card h3 {
            color: #0f4c81;
            margin-bottom: 10px;
        }

        .about {
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }

        footer {
            background: #0f4c81;
            color: white;
            text-align: center;
            padding: 20px;
            margin-top: 40px;
        }

        @media (max-width: 600px) {
            header h1 {
                font-size: 2rem;
            }
        }
    </style>
</head>
<body>

<header>
    <h1>Adventure Trails Tourism</h1>
    <p>
        Explore breathtaking destinations with our trusted tourism services.
        We create unforgettable travel experiences for families, groups, and solo travelers.
    </p>
</header>

<div class="container">
    <h2 class="section-title">Our Services</h2>

    <div class="services">
        <div class="card">
            <h3>Holiday Packages</h3>
            <p>
                Customized domestic and international tour packages designed to fit your budget and preferences.
            </p>
        </div>

        <div class="card">
            <h3>Hotel Booking</h3>
            <p>
                Comfortable and verified hotel accommodations with competitive pricing and quality service.
            </p>
        </div>

        <div class="card">
            <h3>Adventure Tours</h3>
            <p>
                Trekking, camping, sightseeing, and adventure activities guided by experienced professionals.
            </p>
        </div>

        <div class="card">
            <h3>Transport Services</h3>
            <p>
                Reliable transportation arrangements including airport transfers and local travel support.
            </p>
        </div>
    </div>
</div>

<div class="container">
    <h2 class="section-title">Why Choose Us?</h2>

    <div class="about">
        <p>
            Adventure Trails Tourism is dedicated to providing safe, enjoyable,
            and memorable travel experiences. Our team focuses on customer satisfaction,
            carefully planned itineraries, professional support, and transparent pricing.
            Whether you are looking for a relaxing holiday, a family vacation, or an
            exciting adventure trip, we help you discover the best destinations with confidence.
        </p>
    </div>
</div>

<footer>
    <p>&copy; 2026 Adventure Trails Tourism. All Rights Reserved.</p>
</footer>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)


