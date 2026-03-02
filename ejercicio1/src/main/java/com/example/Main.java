package com.example;

public class Main {
    public static void main(String[] args) {
        Usuario usuario1 = new Usuario();
        Usuario usuario2 = new Usuario();

        usuario1.nombre= "juan";
        usuario1.apellido= "velez";
        usuario1.email= "juanvelez@gmail.com";
        usuario1.edad= 25;

        usuario2.nombre= "maria";
        usuario2.apellido= "cardona";
        usuario2.email= "mariaca@gmail.com";
        usuario2.edad= 20;

        System.out.println("-------------------------------------------------------------------------------");
        usuario1.saludar();
        usuario1.mostrarinformacion();
        System.out.println("-------------------------------------------------------------------------------");
        usuario2.saludar();
        usuario2.mostrarinformacion();

    }

    public static void saludar(){
        System.out.println("hola grupo");
    }
    

}



