import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'dart:convert';

void main() {
runApp(const CampusAI());
}

class CampusAI extends StatelessWidget {
const CampusAI({super.key});

@override
Widget build(BuildContext context) {
return MaterialApp(
title: 'Campus AI',
debugShowCheckedModeBanner: false,
theme: ThemeData(primarySwatch: Colors.blue),
home: ChatPage(),
);
}
}

class ChatPage extends StatefulWidget {
@override
State<ChatPage> createState() => _ChatPageState();
}

class _ChatPageState extends State<ChatPage> {

final TextEditingController controller = TextEditingController();

List<Map<String, String>> messages = [];

Future<void> sendMessage(String text) async {

if (text.isEmpty) return;

setState(() {
  messages.add({
    "role": "user",
    "text": text
  });
});

controller.clear();

try {

  final response = await http.post(
    Uri.parse("http://192.168.31.70:5000/chat"),
    headers: {"Content-Type": "application/json"},
    body: jsonEncode({
      "message": text
    }),
  );

  final data = jsonDecode(response.body);

  setState(() {
    messages.add({
      "role": "bot",
      "text": data["answer"] ?? "No response"
    });
  });

} catch (e) {

  setState(() {
    messages.add({
      "role": "bot",
      "text": "Server connection error"
    });
  });

}

}

@override
Widget build(BuildContext context) {

return Scaffold(

  appBar: AppBar(
    title: const Text("Campus AI Assistant"),
  ),

  body: Column(

    children: [

      Expanded(
        child: ListView.builder(
          itemCount: messages.length,
          itemBuilder: (context, index) {

            final msg = messages[index];

            bool isUser = msg["role"] == "user";

            return Container(
              alignment: isUser
                  ? Alignment.centerRight
                  : Alignment.centerLeft,

              padding: const EdgeInsets.symmetric(
                horizontal: 10,
                vertical: 6,
              ),

              child: Container(
                padding: const EdgeInsets.all(12),

                decoration: BoxDecoration(
                  color: isUser
                      ? Colors.blue
                      : Colors.grey.shade300,

                  borderRadius: BorderRadius.circular(12),
                ),

                child: Text(
                  msg["text"] ?? "",
                  style: TextStyle(
                    color: isUser
                        ? Colors.white
                        : Colors.black,
                  ),
                ),
              ),
            );
          },
        ),
      ),

      Container(
        padding: const EdgeInsets.symmetric(
          horizontal: 10,
          vertical: 8,
        ),

        child: Row(
          children: [

            Expanded(
              child: TextField(
                controller: controller,
                decoration: const InputDecoration(
                  hintText: "Ask something about campus...",
                  border: OutlineInputBorder(),
                ),
              ),
            ),

            const SizedBox(width: 8),

            IconButton(
              icon: const Icon(Icons.send, color: Colors.blue),

              onPressed: () {
                sendMessage(controller.text);
              },
            )

          ],
        ),
      )

    ],
  ),
);


}
}
