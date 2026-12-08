from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def homepage():
    return 'To - Do List'

items = [
    {'id': 1, 'name': 'item1', 'description':'this is item1'},
    {'id': 2, 'name': 'item2', 'description':'this is item2'}
]

# GET: Retrieve all items
@app.route('/items', methods=['GET'])
def getitems():
    return jsonify(items)

# GET: Retrieve a specific item by id
@app.route('/items/<int:item_id>', methods=['GET'])
def getitem(item_id):
    item = next((item for item in items if item['id'] == item_id), None)
    if item is None:
        return jsonify({'Error': "Item not found"})
    return jsonify(item)

# POST: Create a new item
@app.route('/items', methods=['POST'])
def createitem():
    if not request.json or 'name' not in request.json:
        return jsonify({"Error": "item name is required"})
    
    new_item = {
        'id': items[-1]['id'] + 1 if items else 1, 
        'name': request.json['name'],
        'description': request.json.get('description', '')
    }
    items.append(new_item)
    return jsonify(new_item)

# PUT: Update an existing item
@app.route('/items/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    item = next((item for item in items if item["id"] == item_id), None)
    if item is None:
        return jsonify({"error": "Item not found"})
    
    item['name'] = request.json.get('name', item['name'])
    item['description'] = request.json.get('description', item['description'])
    return jsonify(item)

# DELETE: Delete an item
@app.route('/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    global items
    items = [item for item in items if item["id"] != item_id]
    return jsonify({"result": "Item deleted"})

if __name__ == '__main__':
    app.run(debug=True)
