from flask import Flask, request, render_template, redirect, url_for
row = c.fetchone()
except Exception as e:
conn.close()
return f"DB error: {e}", 500
conn.close()
if row:
return f"Welcome, {username}!"
else:
return "Login failed"


# Command injection demo: using os.system with user-controlled input
@app.route('/ping')
def ping():
host = request.args.get('host', '')
if not host:
return 'Provide ?host=127.0.0.1'
# INSECURE: directly embedding user input into shell command
cmd = f"ping -c 1 {host}"
rc = os.system(cmd)
return f"Executed: {cmd} (rc={rc})"


# Insecure file upload (no validation, saves filename directly)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route('/upload', methods=['GET', 'POST'])
def upload():
if request.method == 'GET':
return '''<form method="post" enctype="multipart/form-data">
file: <input type="file" name="file"><br>
<input type="submit">
</form>'''
f = request.files.get('file')
if not f:
return 'No file uploaded', 400
filename = f.filename
# INSECURE: saving with user-supplied filename (path traversal possible)
save_path = os.path.join(UPLOAD_FOLDER, filename)
f.save(save_path)
return f'Saved to {save_path}'


if __name__ == '__main__':
init_db()
app.run(host='0.0.0.0', port=5000, debug=True)