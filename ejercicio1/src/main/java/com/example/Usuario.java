package com.example;

public class Usuario {

    String nombre;
    String apellido;
    String email;
    int edad;

    public void saludar(){
        System.out.println("Hola yo soy " + nombre);
    }

    public void mostrarinformacion(){
        System.out.println("Nombre: " + nombre);
        System.out.println("apellido: " + apellido);
        System.out.println("email: " + email);
        System.out.println("edad: " + edad);
    }


}
