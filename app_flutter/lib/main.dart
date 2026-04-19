import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      home: HomePage(),
    );
  }
}

class HomePage extends StatefulWidget {
  const HomePage({super.key});

  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  String resposta = "Carregando...";

  @override
  void initState() {
    super.initState();
    buscarDados();
  }

  Future<void> buscarDados() async {
    final url = Uri.parse("http://10.0.2.2:8000/");

    try {
      final response = await http.get(url);

      setState(() {
        resposta = response.body;
      });
    } catch (e) {
      setState(() {
        resposta = "Erro ao conectar com API";
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("Teste API")),
      body: Center(
        child: Text(resposta),
      ),
    );
  }
}
