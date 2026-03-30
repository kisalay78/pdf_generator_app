import 'package:http/http.dart' as http;
import 'dart:convert';

class ApiService {
  static Future<String> generateQuestions(String pdfUrl) async {
    final response = await http.post(
      Uri.parse("http://10.0.2.2:5000/generate"),
      headers: {"Content-Type": "application/json"},
      body: jsonEncode({"pdf_url": pdfUrl}),
    );

    return response.body;
  }
}