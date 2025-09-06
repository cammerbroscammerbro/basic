from flask import Flask, render_template, request, redirect
import yt_dlp

app = Flask(__name__)

def get_info(url):
    ydl_opts = {"format": "bestaudio/best", "quiet": True}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        return info

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        url = request.form.get("url")
        if not url:
            return render_template("index.html", error="Please enter a URL")

        try:
            info = get_info(url)
            formats = []

            for f in info["formats"]:
                if f.get("url") and f.get("ext") in ["mp4", "webm", "m4a", "mp3"]:
                    formats.append({
                        "quality": f.get("format_note", "unknown"),
                        "ext": f.get("ext"),
                        "url": f.get("url")
                    })

            return render_template("index.html", info=info, formats=formats)

        except Exception as e:
            return render_template("index.html", error=str(e))

    return render_template("index.html")


@app.route("/download")
def download():
    url = request.args.get("url")
    if not url:
        return "No URL", 400
    return redirect(url)  # redirect to YouTube CDN link


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
