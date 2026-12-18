export const formats = [
  {
    id: "monopage",
    title: "Site monopage",
    price: 690,
    lead: "Pour présenter une activité sans multiplier les pages.",
    description:
      "Vos services, quelques réalisations et vos coordonnées, sur une seule page que l’on parcourt en défilant.",
  },
  {
    id: "multipage",
    title: "Site multipage",
    price: 1190,
    lead: "Pour donner de la place à plusieurs services ou réalisations.",
    description:
      "Jusqu’à 5 pages avec une navigation dédiée : accueil, services, réalisations, à propos et contact, par exemple.",
  },
] as const;

export const extras = [
  {
    title: "Référencement local approfondi",
    price: 250,
    description:
      "Travail sur les recherches liées à vos services et à votre zone d’activité.",
  },
  {
    title: "Prise de rendez-vous en ligne",
    price: 120,
    description:
      "Intégration de votre outil de réservation. Son éventuel abonnement est séparé.",
  },
  {
    title: "Aide à la rédaction",
    price: 240,
    description:
      "Organisation et réécriture de vos textes à partir de vos éléments.",
  },
] as const;

export const euros = (amount: number) =>
  new Intl.NumberFormat("fr-FR", {
    style: "currency",
    currency: "EUR",
    maximumFractionDigits: 0,
  }).format(amount);

export type EstimateLine = { label: string; price: number | null };

export const estimateLines = (form: HTMLFormElement): EstimateLine[] =>
  [...form.querySelectorAll<HTMLInputElement>("input:checked")].map(
    (input) => ({
      label: input.dataset.label ?? "",
      price: Number(input.value),
    }),
  );

export const totalPrice = (items: EstimateLine[]) =>
  items.reduce((sum, item) => sum + (item.price ?? 0), 0);
