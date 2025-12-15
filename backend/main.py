from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import database
from database import Recipe, SessionLocal

app = Flask(__name__)
CORS(app)

@app.route('/')
def funct():
    return "bingo"

@app.route('/recipes')
def get_recipes():
    try:
        db = SessionLocal()
        page = request.args.get('page', default=1, type=int)
        limit = request.args.get('limit', default=10, type=int)
        recipes_query = db.query(Recipe).order_by(Recipe.rating.desc())
        total = recipes_query.count()
        offset = (page - 1) * limit
        recipes = recipes_query.offset(offset).limit(limit).all()
        
        recipes_list = []
        for r in recipes:
            nutrients = r.nutrients
            if isinstance(nutrients, str):
                if nutrients:
                    nutrients = json.loads(nutrients)
                else:
                    nutrients = None
            recipes_list.append({
                "id": r.id, "cuisine": r.cuisine, "title": r.title, "rating": r.rating, 
                "prep_time": r.prep_time, "cook_time": r.cook_time, "total_time": r.total_time,
                "description": r.description, "nutrients": nutrients, "serves": r.serves
            })
        
        db.close()
        return jsonify({
            "page": page, "limit": limit, "total": total, "recipes": recipes_list
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/recipes/search')
def query_params():
    try:
        db = SessionLocal()
        query = db.query(Recipe)
        
        for field in ['total_time', 'rating']:
            gt = request.args.get(f'{field}_gt', type=float)
            lt = request.args.get(f'{field}_lt', type=float)
            eq = request.args.get(f'{field}_eq', type=float)
            if gt is not None:
                query = query.filter(getattr(Recipe, field) > gt)
            if lt is not None:
                query = query.filter(getattr(Recipe, field) < lt)
            if eq is not None:
                query = query.filter(getattr(Recipe, field) == eq)
        
        title = request.args.get('title')
        if title:
            query = query.filter(Recipe.title.ilike(f"%{title}%"))
        
        cuisine = request.args.get('cuisine')
        if cuisine:
            query = query.filter(Recipe.cuisine.ilike(f"%{cuisine}%"))
        
        results = query.all()
        recipes_list = []
        for r in results:
            nutrients = r.nutrients
            if isinstance(nutrients, str):
                if nutrients:
                    nutrients = json.loads(nutrients)
                else:
                    nutrients = None
            recipes_list.append({
                "id": r.id, "cuisine": r.cuisine, "title": r.title, "rating": r.rating, 
                "prep_time": r.prep_time, "cook_time": r.cook_time, "total_time": r.total_time,
                "description": r.description, "nutrients": nutrients, "serves": r.serves
            })
        
        db.close()
        return jsonify({"recipes": recipes_list, "total": len(recipes_list)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500 

if __name__ =='__main__':
    app.run()