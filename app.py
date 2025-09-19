# app.py - Production ready version cho Render
import os
from flask import Flask, jsonify, request
from flask_cors import CORS
import logging

# Cấu hình logging cho production
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)  # Cho phép CORS

# Import functions với error handling
try:
    # Thay thế bằng mock functions cho production
    # Trong production thật, bạn sẽ cần upload các file này
    logger.info("✅ Khởi tạo mock functions cho demo")
    
    def search_order_on_crm(order_id):
        """Mock function - thay thế bằng code thật khi deploy"""
        return {
            "status": "success",
            "message": f"Tìm thấy đơn hàng {order_id}",
            "order_data": {
                "id": order_id,
                "customer": "Khách hàng demo",
                "status": "Đang xử lý"
            }
        }
    
    def process_order_with_extraction(order_id, save_to_file=True):
        """Mock function - thay thế bằng code thật khi deploy"""
        return {
            "status": "success",
            "notes": {
                "note1": "Ghi chú demo 1",
                "note2": "Ghi chú demo 2"
            },
            "image_urls": {
                "img1": "https://example.com/image1.jpg",
                "img2": "https://example.com/image2.jpg"
            },
            "message": f"Trích xuất thành công cho đơn hàng {order_id}"
        }
    
    def run_report_extraction(save_to_file=True):
        """Mock function - thay thế bằng code thật khi deploy"""
        return {
            "status": "success",
            "data": {
                "total_employees": 25,
                "columns_count": 8,
                "report_date": "2024-01-01"
            },
            "message": "Báo cáo được tạo thành công"
        }
    
    logger.info("✅ Sử dụng mock functions cho demo")
    
except ImportError as e:
    logger.error(f"Import error: {e}")
    # Fallback functions nếu import thất bại

@app.route('/')
def home():
    """Trang chủ API"""
    return jsonify({
        "message": "🚀 Flask API đã thay thế ngrok thành công!",
        "status": "running",
        "version": "1.0.0",
        "endpoints": {
            "extract_maket": "/extract-maket/<order_id> [POST]",
            "search_maket": "/search-maket/<order_id> [POST]", 
            "report_lead": "/report-lead [POST]",
            "health": "/health [GET]",
            "test": "/test [GET]"
        },
        "old_url": "localhost:5000 + ngrok",
        "new_url": "https://your-app.onrender.com"
    })

@app.route('/extract-maket/<order_id>', methods=['POST'])
def trigger_extraction(order_id):
    """
    Endpoint để nhận yêu cầu từ n8n và kích hoạt automation trích xuất dữ liệu.
    URL mới: https://your-app.onrender.com/extract-maket/ORDER123
    """
    if not order_id:
        logger.error("Yeu cau khong thanh cong: Thieu ID Don hang.")
        return jsonify({"status": "error", "message": "Thieu ID Don hang"}), 400

    logger.info(f"Nhan duoc yeu cau trich xuat du lieu cho ID Don hang: {order_id}")

    try:
        # GỌI HÀM TRÍCH XUẤT DỮ LIỆU
        result = process_order_with_extraction(order_id, save_to_file=True)

        if result["status"] == "success":
            notes_count = len(result.get('notes', {}))
            images_count = len(result.get('image_urls', {}))
            logger.info(f"Hoan thanh trich xuat cho ID: {order_id}. "
                       f"Ghi chu: {notes_count}, Hinh anh: {images_count}")
            return jsonify(result), 200
        else:
            logger.error(f"Trich xuat that bai cho ID: {order_id}")
            return jsonify(result), 500

    except Exception as e:
        logger.exception(f"Loi nghiem trong khi trich xuat du lieu cho ID: {order_id}")
        return jsonify({
            "status": "error",
            "notes": {},
            "image_urls": {},
            "message": f"Loi server noi bo: {str(e)}"
        }), 500

@app.route('/search-maket/<order_id>', methods=['POST'])
def trigger_search_only(order_id):
    """
    Endpoint để chỉ tìm kiếm đơn hàng (không trích xuất dữ liệu).
    URL mới: https://your-app.onrender.com/search-maket/ORDER123
    """
    if not order_id:
        logger.error("Yeu cau khong thanh cong: Thieu ID Don hang.")
        return jsonify({"status": "error", "message": "Thieu ID Don hang"}), 400

    logger.info(f"Nhan duoc yeu cau tim kiem cho ID Don hang: {order_id}")

    try:
        # GỌI HÀM CHỈ TÌM KIẾM
        result = search_order_on_crm(order_id)

        if result["status"] == "success":
            logger.info(f"Hoan thanh tim kiem cho ID: {order_id}")
            return jsonify(result), 200
        else:
            logger.error(f"Tim kiem that bai cho ID: {order_id}")
            return jsonify(result), 500

    except Exception as e:
        logger.exception(f"Loi nghiem trong khi tim kiem cho ID: {order_id}")
        return jsonify({"status": "error", "message": f"Loi server noi bo: {str(e)}"}), 500

@app.route('/report-lead', methods=['POST'])
def trigger_report_extraction():
    """
    Endpoint để kích hoạt trích xuất báo cáo chuyển đổi lead.
    URL mới: https://your-app.onrender.com/report-lead
    """
    logger.info("Nhận được yêu cầu tạo báo cáo chuyển đổi lead")

    try:
        # Gọi hàm trích xuất báo cáo
        result = run_report_extraction(save_to_file=True)

        if result["status"] == "success":
            logger.info(f"Hoàn thành tạo báo cáo. "
                       f"Nhân viên: {result['data'].get('total_employees', 0)}")
            return jsonify(result), 200
        elif result["status"] == "warning":
            logger.warning(f"Tạo báo cáo có cảnh báo: {result.get('message', '')}")
            return jsonify(result), 200
        else:
            logger.error(f"Tạo báo cáo thất bại: {result.get('message', '')}")
            return jsonify(result), 500

    except Exception as e:
        logger.exception("Lỗi nghiêm trọng khi tạo báo cáo")
        return jsonify({
            "status": "error",
            "message": f"Lỗi server nội bộ: {str(e)}"
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Endpoint kiểm tra sức khỏe API"""
    return jsonify({
        "status": "healthy",
        "message": "API đang hoạt động bình thường",
        "service": "Flask API thay thế ngrok",
        "available_endpoints": [
            "/extract-maket/<order_id> [POST]",
            "/search-maket/<order_id> [POST]",
            "/report-lead [POST]",
            "/health [GET]",
            "/test [GET]"
        ]
    }), 200

@app.route('/test', methods=['GET'])
def test_endpoint():
    """Test endpoint để verify deployment"""
    return jsonify({
        "message": "🎉 API hoạt động thành công!",
        "deployment": "Render.com",
        "replaced": "ngrok",
        "test_commands": {
            "health_check": "curl https://your-app.onrender.com/health",
            "test_extraction": "curl -X POST https://your-app.onrender.com/extract-maket/TEST123",
            "test_search": "curl -X POST https://your-app.onrender.com/search-maket/TEST123",
            "test_report": "curl -X POST https://your-app.onrender.com/report-lead"
        }
    })

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "error": "Endpoint not found",
        "available_endpoints": [
            "/",
            "/extract-maket/<order_id>",
            "/search-maket/<order_id>", 
            "/report-lead",
            "/health",
            "/test"
        ]
    }), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        "error": "Internal server error",
        "message": "Vui lòng kiểm tra logs"
    }), 500

if __name__ == '__main__':
    # Production configuration
    port = int(os.environ.get('PORT', 5000))
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    
    print("🚀 === KHỞI ĐỘNG API SERVER ===")
    print(f"📡 Server chạy tại: http://0.0.0.0:{port}")
    print(f"🌍 Production URL: https://your-app.onrender.com")
    print("\n📋 Các endpoint có sẵn:")
    print("  • POST /extract-maket/<order_id> - Trích xuất dữ liệu đơn hàng")
    print("  • POST /search-maket/<order_id> - Tìm kiếm đơn hàng") 
    print("  • POST /report-lead - Tạo báo cáo chuyển đổi lead")
    print("  • GET /health - Kiểm tra trạng thái API")
    print("  • GET /test - Test deployment")
    print("\n🔄 Thay thế ngrok thành công!")
    print("=" * 50)
    
    app.run(
        host='0.0.0.0', 
        port=port, 
        debug=debug_mode  # False trong production
    )