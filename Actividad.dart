import 'dart:io';

void main() {
  stdout.write("Por favor, ingresa tu primer nombre: ");
  var primerNombre = stdin.readLineSync();

  stdout.write("Por favor, ingresa tu segundo nombre: ");
  var segundoNombre = stdin.readLineSync();

  stdout.write("Por favor, ingresa tu primer apellido: ");
  var primerApellido = stdin.readLineSync();

  stdout.write("Por favor, ingresa tu segundo apellido: ");
  var segundoApellido = stdin.readLineSync();

  stdout.write("Por favor, ingresa tu edad: ");
  var edad = stdin.readLineSync();

  stdout.write("Por favor, ingresa tu año de nacimiento: ");
  var anioNacimiento = stdin.readLineSync();

  print("\nInformación ingresada:");
  print("Primer nombre: $primerNombre");
  print("Segundo nombre: $segundoNombre");
  print("Primer apellido: $primerApellido");
  print("Segundo apellido: $segundoApellido");
  print("Edad: $edad");
  print("Año de nacimiento: $anioNacimiento");
}