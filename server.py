from flask import Flask, render_template, request, redirect, session
import random

app = Flask(__name__)
app.secret_key = "keep_it_safe"

@app.route('/')
def index():
	# if there wasnt a number in the session, we create a new one
	if 'target_num' not in session:
		session['target_num'] = random.randint(1, 100)
		session['attempts'] = 0
		# for saving the situation of losing and winning
		session['status'] = None 
	return render_template("index.html")

@app.route('/guess', methods=['POST'])
def guess():
	session['attempts'] += 1 
	# to storage the numbers and guess one of it
	guess = int(request.form['guess'])
	if guess < session['target_num']:
		session['status'] = 'low'
	elif guess > session['target_num']:
		session['status'] = 'high'
	else:
		session['status'] = 'win'
		# make him lose after trying for 5 times
	if session['attempts'] >=5 and session['status'] != 'win':
		session['status'] = 'lose'

	return redirect('/')

@app.route('/reset')
def reset():
	# clean the session and restart it
	session.clear()
	return redirect('/')

if __name__ == "__main__":
	app.run(debug=True)
