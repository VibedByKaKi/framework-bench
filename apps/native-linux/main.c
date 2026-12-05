#include <gtk/gtk.h>
#include <stdlib.h>
#include <time.h>

static int target, tries;
static GtkWidget *entry, *msg, *attempts;

static void new_game(GtkWidget *w, gpointer d) {
  target = 1 + rand() % 100;
  tries = 0;
  gtk_editable_set_text(GTK_EDITABLE(entry), "");
  gtk_label_set_text(GTK_LABEL(msg), "I picked a number between 1 and 100.");
  gtk_label_set_text(GTK_LABEL(attempts), "Attempts: 0");
}

static void guess(GtkWidget *w, gpointer d) {
  const char *t = gtk_editable_get_text(GTK_EDITABLE(entry));
  char *end;
  long v = strtol(t, &end, 10);
  char buf[64];
  if (end == t) {
    gtk_label_set_text(GTK_LABEL(msg), "Enter a number.");
    return;
  }
  tries++;
  snprintf(buf, sizeof buf, "Attempts: %d", tries);
  gtk_label_set_text(GTK_LABEL(attempts), buf);
  if (v == target) {
    snprintf(buf, sizeof buf, "Correct! It was %d.", target);
    gtk_label_set_text(GTK_LABEL(msg), buf);
  } else {
    gtk_label_set_text(GTK_LABEL(msg), v < target ? "Higher" : "Lower");
  }
}

static void activate(GtkApplication *app, gpointer d) {
  GtkWidget *win = gtk_application_window_new(app);
  gtk_window_set_title(GTK_WINDOW(win), "Guess the number");
  gtk_window_set_default_size(GTK_WINDOW(win), 400, 300);
  GtkWidget *box = gtk_box_new(GTK_ORIENTATION_VERTICAL, 8);
  gtk_widget_set_margin_top(box, 16);
  gtk_widget_set_margin_start(box, 16);
  gtk_widget_set_margin_end(box, 16);
  msg = gtk_label_new("");
  attempts = gtk_label_new("");
  entry = gtk_entry_new();
  GtkWidget *go = gtk_button_new_with_label("Guess");
  GtkWidget *again = gtk_button_new_with_label("New game");
  g_signal_connect(go, "clicked", G_CALLBACK(guess), NULL);
  g_signal_connect(again, "clicked", G_CALLBACK(new_game), NULL);
  gtk_box_append(GTK_BOX(box), msg);
  gtk_box_append(GTK_BOX(box), entry);
  gtk_box_append(GTK_BOX(box), go);
  gtk_box_append(GTK_BOX(box), attempts);
  gtk_box_append(GTK_BOX(box), again);
  gtk_window_set_child(GTK_WINDOW(win), box);
  new_game(NULL, NULL);
  gtk_window_present(GTK_WINDOW(win));
}

int main(int argc, char **argv) {
  srand((unsigned)time(NULL));
  GtkApplication *app = gtk_application_new("dev.kaki.guess", G_APPLICATION_DEFAULT_FLAGS);
  g_signal_connect(app, "activate", G_CALLBACK(activate), NULL);
  int status = g_application_run(G_APPLICATION(app), argc, argv);
  g_object_unref(app);
  return status;
}
