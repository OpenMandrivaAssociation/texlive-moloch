%global tl_name moloch
%global tl_revision 77913

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.2.0
Release:	%{tl_revision}.1
Summary:	Beamer theme based on Metropolis
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/beamer-contrib/themes/moloch
License:	cc-by-sa-4
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/moloch.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/moloch.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/moloch.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
Moloch is a clean and simple beamer theme. It is a fork of the
Metropolis theme, but has a more minimalistic and slightly less
opinionated design.

