from flask import Flask, request, jsonify, session
from flask_migrate import Migrate
from flask_restful import Api, Resource
from models import db, User, Note, bcrypt

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SECRET_KEY'] = 'super-secret-key'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)
bcrypt.init_app(app)
api = Api(app)


@app.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    if User.query.filter_by(username=data.get('username')).first():
        return jsonify({"error": "User already exists"}), 400
    
    new_user = User(username=data['username'])
    new_user.set_password(data['password'])
    db.session.add(new_user)
    db.session.commit()
    session['user_id'] = new_user.id
    return jsonify({"message": "User created"}), 201

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(username=data.get('username')).first()
    if user and user.check_password(data.get('password')):
        session['user_id'] = user.id
        return jsonify({"message": "Logged in"}), 200
    return jsonify({"error": "Invalid credentials"}), 401

@app.route('/logout', methods=['DELETE'])
def logout():
    session.pop('user_id', None)
    return jsonify({"message": "Logged out"}), 200


class NoteList(Resource):
    def get(self):
        user_id = session.get('user_id')
        if not user_id:
            return {"error": "Unauthorized"}, 401
        
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        notes = Note.query.filter_by(user_id=user_id).paginate(page=page, per_page=per_page, error_out=False)
        return [{"id": n.id, "title": n.title, "content": n.content} for n in notes.items], 200

    def post(self):
        user_id = session.get('user_id')
        if not user_id:
            return {"error": "Unauthorized"}, 401
        
        data = request.get_json()
        new_note = Note(title=data['title'], content=data['content'], user_id=user_id)
        db.session.add(new_note)
        db.session.commit()
        return {"id": new_note.id, "title": new_note.title}, 201

class NoteDetail(Resource):
    def patch(self, note_id):
        user_id = session.get('user_id')
        note = Note.query.get(note_id)
        
        # Access Control (Rubric Requirement)
        if not note or note.user_id != user_id:
            return {"error": "Not found or unauthorized"}, 404
            
        data = request.get_json()
        note.title = data.get('title', note.title)
        note.content = data.get('content', note.content)
        db.session.commit()
        return {"message": "Note updated"}, 200

    def delete(self, note_id):
        user_id = session.get('user_id')
        note = Note.query.get(note_id)
        
        if not note or note.user_id != user_id:
            return {"error": "Not found or unauthorized"}, 404
            
        db.session.delete(note)
        db.session.commit()
        return {"message": "Note deleted"}, 204

api.add_resource(NoteList, '/notes')
api.add_resource(NoteDetail, '/notes/<int:note_id>')

if __name__ == '__main__':
    app.run(port=8080, debug=True)