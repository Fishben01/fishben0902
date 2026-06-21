from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Hello World</title>

        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                overflow: hidden;
                font-family: Arial, Helvetica, sans-serif;
                color: white;
                position: relative;

                /* רקע */
                background:
                    radial-gradient(circle at 15% 30%, rgba(255,255,255,0.10), transparent 10%),
                    radial-gradient(circle at 78% 18%, rgba(255,255,255,0.10), transparent 12%),
                    radial-gradient(circle at 88% 14%, rgba(255,255,255,0.08), transparent 8%),
                    linear-gradient(180deg, #0b0b0d 0%, #111217 45%, #070709 100%);
            }

            /* שכבת משולשים */
            body::before {
                content: "";
                position: absolute;
                inset: 0;
                background-image:
                    linear-gradient(30deg, rgba(255,255,255,0.035) 12%, transparent 12.5%, transparent 87%, rgba(255,255,255,0.035) 87.5%),
                    linear-gradient(150deg, rgba(255,255,255,0.025) 12%, transparent 12.5%, transparent 87%, rgba(255,255,255,0.025) 87.5%),
                    linear-gradient(90deg, rgba(255,255,255,0.02) 2%, transparent 2.5%, transparent 97%, rgba(255,255,255,0.02) 97.5%);
                background-size: 220px 220px, 220px 220px, 140px 140px;
                opacity: 0.4;
                z-index: 0;
            }

            /* שכבת כהות */
            body::after {
                content: "";
                position: absolute;
                inset: 0;
                background: linear-gradient(rgba(0,0,0,0.35), rgba(0,0,0,0.5));
                z-index: 1;
            }

            .content {
                position: relative;
                z-index: 2;
                text-align: center;
            }

            h1 {
                font-size: 110px;
                font-weight: 700;
                letter-spacing: 1px; /* מתוקן */
                text-transform: uppercase;
                color: rgba(255,255,255,0.95);

                /* אפקט עדין */
                text-shadow: 0 0 20px rgba(255,255,255,0.15);
            }

            /* רספונסיבי */
            @media (max-width: 768px) {
                h1 {
                    font-size: 50px;
                }
            }
        </style>
    </head>

    <body>
        <div class="content">
            <h1>HELLO WORLD</h1>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3001)
