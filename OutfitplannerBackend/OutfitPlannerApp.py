import os.path
from flask import Flask, jsonify, request, render_template, send_from_directory, json
from flask_cors import CORS
import pymysql #for mysql connection

# Dynamically build the absolute paths
backend_dir = os.path.dirname(os.path.abspath(__file__))  # OutfitPlannerBackend
frontend_dir = os.path.abspath(os.path.join(backend_dir, '..', 'OutfitPlannerFrontend'))
static_dir = os.path.join(frontend_dir, 'static')
templates_dir = os.path.join(frontend_dir, 'templates')

print(f"Static folder: {static_dir}")
print(f"Templates folder: {templates_dir}")


app = Flask(__name__,
            static_folder=os.path.abspath(static_dir),
            template_folder=os.path.abspath(templates_dir))
CORS(app, resources={
    r"/static/*": {"origins": "*"},
    r"/api/*": {"origins": "*"}
})

def get_db_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="xxxx",
        database="OutfitPlanner",
        port=3306,
        cursorclass= pymysql.cursors.DictCursor
    )


@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory(app.static_folder, filename)




#home page
@app.route('/')
def home():
    return render_template('OPIndex.html')
    # return 'Welcome to your Outfit Planner! 🎀'






# ---------------- USERS ----------------
#GET all users
@app.route('/users', methods=['GET'])
def get_users():
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM userProfile") #cursor.execute to call sql queries
        rows = cursor.fetchall()
        if not rows:
            return jsonify({"error": "User not found."})
        users = []
        for row in rows:
            users.append({
                'userId': row['userId'],
                'userName': row['userName'],
                'userEmail': row['userEmail'],
                'birthDate': str(row['birthDate']),
                'gender': row['gender']
            })
        return jsonify(users)
    finally:
        cursor.close()
        conn.close()

#add user using POST
@app.route('/users', methods=['POST'])
def add_user():
    data = request.get_json()
    print("Received data:", data)
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        if not data:
            return jsonify({"error": "No JSON body received"}), 400

        userName = data.get('userName')
        userEmail = data.get('userEmail')
        birthDate = data.get('birthDate')
        gender = data.get('gender')

        if not userName or not userEmail or not birthDate or not gender:
            return jsonify({"error": "MISSING INFO"}), 400


        cursor.execute(
            "INSERT INTO userProfile (userName, userEmail, birthDate, gender) VALUES (%s, %s, %s, %s)",
            (userName, userEmail, birthDate, gender)
        )
        conn.commit()
        return jsonify({"message": "A new bomb shell enters the villa!"}), 201
    except Exception as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        conn.close()

#update with PUT
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        if not data:
            return jsonify({"error": "No data provided"}), 400

        userName = data.get('userName')
        userEmail = data.get('userEmail')
        birthDate = data.get('birthDate')
        gender = data.get('gender')

        cursor.execute(
            """UPDATE userProfile SET userName = %s, userEmail = %s, birthDate = %s, gender = %s WHERE userId = %s""",
            (userName,userEmail,birthDate,gender,user_id))
        conn.commit()
        return jsonify({"message": "Bombshell updated successfully!"})
    except Exception as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        conn.close()

#delete with DELETE
@app.route('/users/<int:user_id>',methods=['DELETE'])
def delete_user(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM userProfile WHERE userId = %s",
                       (user_id,))
        conn.commit()
        return jsonify({"message": "Bye-bye loser!"})
    finally:
        cursor.close()
        conn.close()

#search and filter using GET
@app.route('/users/search', methods=['GET'])
def search_filter_users():
    keyword = request.args.get('q')
    gender = request.args.get('gender')
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        query = "SELECT * FROM userProfile WHERE 1=1"
        values=[]

        #search
        if keyword:
            kw = f"%{keyword.lower()}%"
            query += " AND (LOWER(userName) LIKE %s OR LOWER(gender) LIKE %s)"
            values.extend([kw]*2)
        #filter
        if gender:
            query += " AND gender = %s"
            values.append(gender)


            cursor.execute(query, values)
            rows = cursor.fetchall()
            users = []
            for row in rows:
                users.append({
                    'userId': row['userId'],
                    'userName': row['userName'],
                    'userEmail': row['userEmail'],
                    'birthDate': str(row['birthDate']),
                    'gender': row['gender']
                })
            return jsonify(users)
    finally:
        cursor.close()
        conn.close()








# ---------------- CLOTHES ----------------
# GET all clothes
@app.route('/clothes', methods=['GET'])
def get_clothes():
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM clothingItem")
        rows = cursor.fetchall()
        clothes = []
        for row in rows:
            clothes.append({
                'clothingId': row['clothingId'],
                'clothingName': row['clothingName'],
                'category': row['category'],
                'subCategory': row['subCategory'],
                'color': row['color'],
                'brand': row['brand']
            })
        return jsonify(clothes)
    finally:
        cursor.close()
        conn.close()


#GET categories
@app.route('/categories')
def get_categories():
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT DISTINCT category FROM clothingItem")
        categories = [row['category'] for row in cursor.fetchall()]
        return jsonify(categories)
    finally:
        cursor.close()
        conn.close()



# POST: Add clothing item
@app.route('/clothes', methods=['POST'])
def add_clothes():
    data = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        if not data or not all(k in data for k in ('clothingName', 'category', 'subCategory', 'color', 'brand')):
            return jsonify({"error": "Missing required fields"}), 400


        cursor.execute(
            "INSERT INTO clothingItem (clothingName, category, subCategory, color, brand) VALUES (%s, %s, %s, %s, %s)",
            (data['clothingName'], data['category'], data['subCategory'], data['color'], data['brand'])
        )
        conn.commit()
        return jsonify({"message": "Clothing item added successfully!"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        conn.close()

#update with PUT
@app.route('/clothes/<int:clothing_id>', methods=['PUT'])
def update_clothes(clothing_id):
    data = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        if not data:
            return jsonify({"error": "Missing data"}), 400

        clothingName = data.get('clothingName')
        category = data.get('category')
        subCategory = data.get('subCategory')
        color = data.get('color')
        brand = data.get('brand')

        cursor.execute(
            """UPDATE clothingItem SET clothingName = %s, category = %s, subCategory = %s, color = %s, brand = %s WHERE clothingId = %s""",
            (clothingName,category,subCategory,color,brand,clothing_id))
        conn.commit()
        return jsonify({"message": "Clothing item updated successfully!"})
    finally:
        cursor.close()
        conn.close()

#delete with DELETE
@app.route('/clothes/<int:clothing_id>',methods=['DELETE'])
def delete_clothes(clothing_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM clothingItem WHERE clothingId = %s",
                       (clothing_id,))
        conn.commit()
        return jsonify({"message": "the item was ugly anyway."})
    finally:
        cursor.close()
        conn.close()

#search and filter
@app.route('/clothes/search', methods=['GET'])
def search_clothes():
    keyword = request.args.get('q') #q let's me find the word i'm searching in any relevant database field using the query LIKE %...%
    # clothingName = request.args.get('clothingName')
    category = request.args.get('category')
    color = request.args.get('color')
    brand = request.args.get('brand')

    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        query = "SELECT * FROM clothingItem WHERE 1=1"
        values = []

        #search
        if keyword:
            kw = f"%{keyword.lower()}%"
            query += """
                AND (
                    LOWER(clothingName) LIKE %s OR
                    LOWER(category) LIKE %s OR
                    LOWER(subCategory) LIKE %s OR
                    LOWER(color) LIKE %s OR
                    LOWER(brand) LIKE %s
                )
            """
            values.extend([kw]*5)

        #filter
        if category:
            query += " AND category = %s"
            values.append(category)
        if color:
            query += " AND color = %s"
            values.append(color)
        if brand:
            query += " AND brand = %s"
            values.append(brand)


        cursor.execute(query, values)
        rows = cursor.fetchall()
        clothes = []
        for row in rows:
            clothes.append({
                'clothingId': row['clothingId'],
                'clothingName': row['clothingName'],
                'category': row['category'],
                'subCategory': row['subCategory'],
                'color': row['color'],
                'brand': row['brand']
            })
        return jsonify(clothes)
    finally:
        cursor.close()
        conn.close()











# ---------------- OUTFITS ----------------

# GET all outfits
@app.route('/outfits', methods=['GET'])
def get_outfits():
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM outfit ORDER BY created_date DESC")
        outfits = cursor.fetchall()
        return jsonify([{
            'outfitNo': row['outfitNo'],
            'outfitName': row['outfitName'],
            'created_date': row['created_date'].strftime('%Y-%m-%d %H:%M:%S') if row['created_date'] else 'N/A'
        } for row in outfits])
    finally:
        cursor.close()
        conn.close()

#GET single outfit dits
@app.route('/outfit/<int:outfit_no>', methods=['GET'])
def get_outfit(outfit_no):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT c.*
            FROM outfitItem oi
            JOIN clothingItem c ON oi.clothingId = c.clothingId
            WHERE oi.outfitNo = %s
        """, (outfit_no,))
        items = cursor.fetchall()
        return jsonify([{
            'clothingId': row['clothingId'],
            'clothingName': row['clothingName'],
            'category': row['category'],
            'color': row['color']
        } for row in items])
    finally:
        cursor.close()
        conn.close()

#get specific user's outfit
@app.route('/users/<int:user_id>/outfits', methods=['GET'])
def get_user_outfits(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        # Note: Cette fonction nécessiterait une table de liaison user-outfit
        # Pour l'instant, on retourne tous les outfits
        cursor.execute("SELECT * FROM outfit ORDER BY created_date DESC")
        outfits = cursor.fetchall()

        return jsonify([{
            'outfitNo': row['outfitNo'],
            'outfitName': row['outfitName'],
            'style': row.get('style'),
            'season': row.get('season'),
            'created_date': row['created_date'].strftime('%Y-%m-%d %H:%M:%S') if row.get('created_date') else None
        } for row in outfits])
    finally:
        cursor.close()
        conn.close()

#generate outfit
@app.route('/generate-outfit', methods=['POST'])
def generate_outfit():
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        categories = ['T-shirt', 'Jumper', 'Jeans', 'Dress', 'Bag', 'Shoes']
        outfit_items = {}
        for category in categories:
            cursor.execute("""
                SELECT * FROM clothingItem 
                WHERE category = %s 
                ORDER BY RAND() 
                LIMIT 1
            """, (category,))
            if result := cursor.fetchone():
                outfit_items[category] = result
        cursor.execute("INSERT INTO outfit (outfitName) VALUES ('Auto-generated Outfit')")
        outfit_no = cursor.lastrowid
        for category, item in outfit_items.items():
            cursor.execute("""
                INSERT INTO outfitItem (outfitNo, clothingId)
                VALUES (%s, %s)
            """, (outfit_no, item['clothingId']))
        conn.commit()
        return jsonify({
            'message': 'Outfit created!',
            'outfit_id': outfit_no,
            'items': outfit_items
        })
    except Exception as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        conn.close()

#create outfit?
@app.route('/outfits', methods=['POST'])
def create_outfit():
    data = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        outfit_name = data.get('outfitName', 'New Outfit')
        style = data.get('style')
        season = data.get('season')

        cursor.execute(
            "INSERT INTO outfit (outfitName, style, season) VALUES (%s, %s, %s)",
            (outfit_name, style, season)
        )
        outfit_id = cursor.lastrowid
        conn.commit()

        return jsonify({
            "message": "Outfit created successfully!",
            "outfitNo": outfit_id
        }), 201
    except Exception as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        conn.close()

#update with PUT
@app.route('/outfits/<int:outfit_no>', methods=['PUT'])
def update_outfits(outfit_no):
    data = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        if not data:
            return jsonify({"error": "Missing data"}), 400

        outfitName = data.get('outfitName')
        style = data.get('style')
        season = data.get('season')

        cursor.execute(
            """UPDATE outfit SET outfitName = %s, style = %s, season = %s WHERE outfitNo = %s""",
            (outfitName,style,season,outfit_no))
        conn.commit()
        return jsonify({"message": "that outfit is pretty gorg!"})
    finally:
        cursor.close()
        conn.close()



#save outfit
@app.route('/save-outfit/<int:outfit_id>', methods=['POST'])
def explicit_save_outfit(outfit_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        # Just update the outfit name if needed
        cursor.execute("UPDATE outfit SET outfitName = 'Saved Outfit' WHERE outfitNo = %s", (outfit_id,))
        conn.commit()
        return jsonify({"message": "Outfit saved successfully!"})
    except Exception as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        conn.close()

#outfit details
@app.route('/outfits/<int:outfit_no>', methods=['GET'])
def get_outfit_details(outfit_no):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        # Obtenir les informations de l'outfit
        cursor.execute("SELECT * FROM outfit WHERE outfitNo = %s", (outfit_no,))
        outfit = cursor.fetchone()

        if not outfit:
            return jsonify({"error": "Outfit not found"}), 404

        # Obtenir les items de l'outfit
        cursor.execute("""
            SELECT c.* 
            FROM outfitItem oi
            JOIN clothingItem c ON oi.clothingId = c.clothingId
            WHERE oi.outfitNo = %s
        """, (outfit_no,))
        items = cursor.fetchall()

        return jsonify({
            'outfitNo': outfit['outfitNo'],
            'outfitName': outfit['outfitName'],
            'style': outfit.get('style'),
            'season': outfit.get('season'),
            'created_date': outfit['created_date'].strftime('%Y-%m-%d %H:%M:%S') if outfit.get(
                'created_date') else None,
            'items': [{
                'clothingId': item['clothingId'],
                'clothingName': item['clothingName'],
                'category': item['category'],
                'subCategory': item['subCategory'],
                'color': item['color'],
                'brand': item['brand']
            } for item in items]
        })
    finally:
        cursor.close()
        conn.close()

#delete with DELETE
@app.route('/outfits/<int:outfit_no>',methods=['DELETE'])
def delete_outfits(outfit_no):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM outfitItem WHERE outfitNo = %s", (outfit_no,))
        cursor.execute("DELETE FROM outfit WHERE outfitNo = %s",
                       (outfit_no,))
        conn.commit()
        return jsonify({"message": "that outfit was ugly anyway."})
    finally:
        cursor.close()
        conn.close()

#search and find
@app.route('/outfits/search', methods=['GET'])
def search_outfits():
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        keyword = request.args.get('q')
        season = request.args.get('season')
        style = request.args.get('style')

        query = "SELECT * FROM outfit WHERE 1=1"
        values = []

        if keyword:
            kw = f"%{keyword.lower()}%"
            query += """
                AND (
                    LOWER(outfitName) LIKE %s OR
                    LOWER(style) LIKE %s OR
                    LOWER(season) LIKE %s
                )
            """
            values.extend([kw]*3)
        #filter
        if season:
            query += " AND season = %s"
            values.append(season)
        if style:
            query += " AND style = %s"
            values.append(style)

        cursor.execute(query, values)
        rows = cursor.fetchall()
        outfits = []
        for row in rows:
            outfits.append({
                'outfitName': row['outfitName'],
                'style': row['style'],
                'season': row['season']
            })
        return jsonify(outfits)
    finally:
        cursor.close()
        conn.close()







#N-N CONECETIONS

# ---------------- WARDROBE ----------------
#see wardrobe through user using GET
@app.route('/wardrobe/<int:user_id>', methods=['GET'])
def get_wardrobe(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT c.clothingId, c.clothingName, c.category, c.color 
            FROM wardrobe w
            JOIN clothingItem c ON w.clothingId = c.clothingId
            WHERE w.userId = %s
        """, (user_id,))
        rows = cursor.fetchall()
        wardrobe = []
        for row in rows:
            wardrobe.append({
                'clothingId': row['clothingId'],
                'clothingName': row['clothingName'],
                'category': row['category'],
                'color': row['color']
            })
        return jsonify(wardrobe)
    finally:
        cursor.close()
        conn.close()

#add clothing item to user's wardrobe
@app.route('/wardrobe', methods=['POST'])
def add_to_wardrobe():
    data = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        userId = data.get('userId')
        clothingId = data.get('clothingId')
        if not userId or not clothingId:
            return jsonify({"error": "Missing user Id or clothing Id"}), 400

        cursor.execute("SELECT userId FROM userProfile WHERE userId = %s", (userId,))
        if not cursor.fetchone():
            return jsonify({"error": "Couldn't find you..."}), 404

        cursor.execute("SELECT clothingId FROM clothingItem WHERE clothingId = %s", (clothingId,))
        if not cursor.fetchone():
            return jsonify({"error": "Could not find the item you are looking for."}), 404

        cursor.execute("INSERT INTO wardrobe (userId, clothingId) VALUES (%s, %s)", (userId, clothingId))
        conn.commit()
        return jsonify({"message": "Clothing added to wardrobe!"})
    finally:
        cursor.close()
        conn.close()

#remove clothing item from user's wardrobe
@app.route('/wardrobe', methods=['DELETE'])
def remove_from_wardrobe():
    data = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        userId = data.get('userId')
        clothingId = data.get('clothingId')
        if not userId or not clothingId:
            return jsonify({"error": "Missing userId or clothingId"}), 400

        cursor.execute("SELECT userId FROM userProfile WHERE userId = %s", (userId,))
        if not cursor.fetchone():
            return jsonify({"error": "User does not exist"}), 404

        cursor.execute("DELETE FROM wardrobe WHERE userId = %s AND clothingId = %s", (userId, clothingId))
        conn.commit()
        return jsonify({"message": "Clothing removed from wardrobe."})
    except Exception as e:
        conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        conn.close()




# ---------------- OUTFITITEMS ----------------
# view items in an outfit
@app.route('/outfitItems/<int:outfit_no>', methods=['GET'])
def get_outfit_items(outfit_no):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT c.clothingId, c.clothingName, c.category, c.color 
            FROM outfitItem oi
            JOIN clothingItem c ON oi.clothingId = c.clothingId
            WHERE oi.outfitNo = %s
        """, (outfit_no,))
        rows = cursor.fetchall()
        outfit_items = []
        for row in rows:
            outfit_items.append({
                'clothingId': row['clothingId'],
                'clothingName': row['clothingName'],
                'category': row['category'],
                'color': row['color']
            })
        return jsonify(outfit_items)
    finally:
        cursor.close()
        conn.close()

#add clothing item to outfit
@app.route('/outfitItems', methods=['POST'])
def add_to_outfit():
    data = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        outfitNo = data.get('outfitNo')
        clothingId = data.get('clothingId')
        if not outfitNo or not clothingId:
            return jsonify({"error": "Missing outfitNo or clothingId"}), 400
        cursor.execute("INSERT INTO outfitItem (outfitNo, clothingId) VALUES (%s, %s)", (outfitNo, clothingId))
        conn.commit()
        return jsonify({"message": "Clothing added to outfit!"})
    finally:
        cursor.close()
        conn.close()

#remove clothing item from outfit
@app.route('/outfitItems', methods=['DELETE'])
def remove_from_outfit():
    data = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        outfitNo = data.get('outfitNo')
        clothingId = data.get('clothingId')
        if not outfitNo or not clothingId:
            return jsonify({"error": "Missing outfitNo or clothingId"}), 400
        cursor.execute("DELETE FROM outfitItem WHERE outfitNo = %s AND clothingId = %s", (outfitNo, clothingId))
        conn.commit()
        return jsonify({"message": "Clothing removed from outfit."})
    finally:
        cursor.close()
        conn.close()


#debug
@app.after_request
def add_cors_headers(response):
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type'
    return response



# ---------------- RUN APP ----------------

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001) #tells flask to listen to all network interfaces (not just localhost)
