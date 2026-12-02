using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.IO;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Windows.Forms;

namespace Programa_login
{
    public partial class Form1 : Form
    {
        // Lista simple de usuarios.
        // Cada usuario es: [0] = nombre, [1] = contraseña, [2] = rol.
        List<string[]> usuarios = new List<string[]>();

        string usuarioActual = "";

        // Archivo donde se guardan los usuarios.
        string archivoUsuarios = Application.StartupPath + "\\usuarios.txt";

        public Form1()
        {
            InitializeComponent();

            comboBox1.SelectedIndex = 0;

            CargarUsuarios();
            MostrarUsuarios();

            // El panel de administrador empieza oculto.
            MostrarPanelAdmin(false);
        }

        // Lee los usuarios guardados. Si no hay archivo, crea los de prueba.
        private void CargarUsuarios()
        {
            try
            {
                if (File.Exists(archivoUsuarios))
                {
                    string[] lineas = File.ReadAllLines(archivoUsuarios);

                    for (int i = 0; i < lineas.Length; i++)
                    {
                        string[] datos = lineas[i].Split('|');

                        if (datos.Length == 3)
                        {
                            usuarios.Add(new string[] { datos[0], datos[1], datos[2] });
                        }
                    }
                }
            }
            catch (Exception)
            {
                // Si hay un error al leer, se usan los usuarios de prueba.
            }

            if (usuarios.Count == 0)
            {
                usuarios.Add(new string[] { "admin", "admin123", "Administrador" });
                usuarios.Add(new string[] { "usuario", "usuario123", "Usuario" });
                GuardarUsuarios();
            }
        }

        // Guarda la lista completa en el archivo.
        private void GuardarUsuarios()
        {
            try
            {
                using (StreamWriter archivo = new StreamWriter(archivoUsuarios, false))
                {
                    for (int i = 0; i < usuarios.Count; i++)
                    {
                        archivo.WriteLine(
                            usuarios[i][0] + "|" +
                            usuarios[i][1] + "|" +
                            usuarios[i][2]);
                    }
                }
            }
            catch (Exception)
            {
                MessageBox.Show("No se pudo guardar la lista de usuarios.");
            }
        }

        // Muestra la lista de usuarios en el ListBox.
        private void MostrarUsuarios()
        {
            lstUsuarios.Items.Clear();

            for (int i = 0; i < usuarios.Count; i++)
            {
                lstUsuarios.Items.Add(
                    usuarios[i][0] + " | " +
                    usuarios[i][1] + " | " +
                    usuarios[i][2]);
            }
        }

        // Muestra u oculta los controles de administrador.
        private void MostrarPanelAdmin(bool mostrar)
        {
            label6.Visible = mostrar;
            label7.Visible = mostrar;
            textBox3.Visible = mostrar;
            label8.Visible = mostrar;
            textBox4.Visible = mostrar;
            label9.Visible = mostrar;
            comboBox1.Visible = mostrar;
            button2.Visible = mostrar;
            button3.Visible = mostrar;
            label10.Visible = mostrar;
        }

        // Botón "ingresar".
        private void button1_Click(object sender, EventArgs e)
        {
            string nombre = textBox1.Text.Trim();
            string clave = textBox2.Text;
            bool encontrado = false;

            for (int i = 0; i < usuarios.Count; i++)
            {
                if (usuarios[i][0].ToLower() == nombre.ToLower() &&
                    usuarios[i][1] == clave)
                {
                    encontrado = true;
                    usuarioActual = usuarios[i][0];
                    label11.Text = "Bienvenido/a " + usuarios[i][0] +
                                   ". Rol: " + usuarios[i][2];

                    // Solo el administrador puede agregar y eliminar.
                    MostrarPanelAdmin(usuarios[i][2] == "Administrador");
                    break;
                }
            }

            if (!encontrado)
            {
                label11.Text = "Usuario o contraseña incorrectos.";
                textBox2.Clear();
                MostrarPanelAdmin(false);
            }
        }

        // Botón "agregar" (solo administrador).
        private void button2_Click(object sender, EventArgs e)
        {
            string nombre = textBox3.Text.Trim();
            string clave = textBox4.Text;
            string rol = comboBox1.SelectedItem.ToString();

            if (nombre == "" || clave == "")
            {
                label10.Text = "Completá usuario y contraseña.";
                return;
            }

            for (int i = 0; i < usuarios.Count; i++)
            {
                if (usuarios[i][0].ToLower() == nombre.ToLower())
                {
                    label10.Text = "Ese usuario ya existe.";
                    return;
                }
            }

            usuarios.Add(new string[] { nombre, clave, rol });
            GuardarUsuarios();
            MostrarUsuarios();
            textBox3.Clear();
            textBox4.Clear();
            label10.Text = "Usuario agregado.";
        }

        // Botón "eliminar" (solo administrador).
        private void button3_Click(object sender, EventArgs e)
        {
            if (lstUsuarios.SelectedIndex == -1)
            {
                label10.Text = "Seleccioná un usuario de la lista.";
                return;
            }

            string nombre = usuarios[lstUsuarios.SelectedIndex][0];

            if (nombre.ToLower() == usuarioActual.ToLower())
            {
                label10.Text = "No podés eliminar tu propia cuenta.";
                return;
            }

            usuarios.RemoveAt(lstUsuarios.SelectedIndex);
            GuardarUsuarios();
            MostrarUsuarios();
            label10.Text = "Usuario eliminado.";
        }
    }
}
