from flask import Flask, request, jsonify
import random
import re

app = Flask(__name__)

TEMPLATES = {
    'blog_intro': [
        "In today's fast-paced world, {topic} has become more relevant than ever. Whether you're a beginner or an expert, understanding {topic} can transform the way you {action}.",
        "Have you ever wondered about {topic}? You're not alone. Millions of people are discovering how {topic} can help them {action} more effectively.",
        "{topic} is revolutionizing the way we think about {field}. In this article, we'll explore how you can leverage {topic} to {action}.",
    ],
    'product_description': [
        "Introducing our premium {product} — designed for those who demand excellence. Built with {feature1} and {feature2}, this {product} delivers unmatched {benefit}.",
        "Meet the {product} that's changing the game. With cutting-edge {feature1} and innovative {feature2}, experience {benefit} like never before.",
        "Elevate your experience with our {product}. Featuring {feature1} and {feature2}, it's crafted to deliver superior {benefit} every single time.",
    ],
    'social_media': [
        "🔥 {hook} — Here's what nobody tells you about {topic}. Thread 👇",
        "💡 {number} things I learned about {topic} that changed everything: {hook}",
        "Stop scrolling! If you care about {topic}, you NEED to know this: {hook} 🚀",
    ],
    'email_subject': [
        "Don't miss out: {offer} ends soon",
        "{name}, here's your exclusive {offer}",
        "⚡ Limited time: {offer} — Act now",
        "The secret to {benefit} (hint: {offer})",
    ],
    'meta_description': [
        "Discover {topic} tips, strategies, and insights. Learn how to {action} with our comprehensive guide. {cta}",
        "Looking for the best {topic} resources? Our expert guide covers everything you need to {action}. {cta}",
    ]
}

POWER_WORDS = ['exclusive','proven','ultimate','essential','powerful','breakthrough','revolutionary','game-changing','transformative','cutting-edge']
CTAS = ['Get started today!','Learn more now.','Start your journey.','Discover more.','Try it free.','Join thousands of satisfied users.']

@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json()
    if not data or 'type' not in data:
        return jsonify({'error': 'Missing "type" field', 'available_types': list(TEMPLATES.keys())}), 400
    
    content_type = data['type']
    if content_type not in TEMPLATES:
        return jsonify({'error': f'Unknown type: {content_type}', 'available_types': list(TEMPLATES.keys())}), 400
    
    params = data.get('params', {})
    params.setdefault('topic', 'technology')
    params.setdefault('action', 'achieve your goals')
    params.setdefault('field', 'modern business')
    params.setdefault('product', 'solution')
    params.setdefault('feature1', 'advanced technology')
    params.setdefault('feature2', 'elegant design')
    params.setdefault('benefit', 'performance')
    params.setdefault('hook', 'This changes everything')
    params.setdefault('number', str(random.randint(3, 10)))
    params.setdefault('offer', 'special deal')
    params.setdefault('name', 'Friend')
    params.setdefault('cta', random.choice(CTAS))
    
    variations = data.get('variations', 3)
    templates = TEMPLATES[content_type]
    
    results = []
    for i in range(min(variations, len(templates))):
        template = templates[i % len(templates)]
        try:
            content = template.format(**params)
        except KeyError as e:
            content = template
        results.append({
            'variation': i + 1,
            'content': content,
            'word_count': len(content.split()),
            'power_words_used': [w for w in POWER_WORDS if w in content.lower()]
        })
    
    return jsonify({
        'type': content_type,
        'results': results,
        'total_variations': len(results)
    })

@app.route('/types', methods=['GET'])
def get_types():
    return jsonify({
        'available_types': list(TEMPLATES.keys()),
        'description': {
            'blog_intro': 'Generate engaging blog post introductions',
            'product_description': 'Create compelling product descriptions',
            'social_media': 'Generate viral social media posts',
            'email_subject': 'Create high-converting email subject lines',
            'meta_description': 'Generate SEO-friendly meta descriptions'
        }
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'service': 'Content Generator API v1.0'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003)
