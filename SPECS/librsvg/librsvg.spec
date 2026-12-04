# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%bcond doc 1
%bcond tests 1

%global cairo_version 1.18.0

Name:           librsvg
Version:        2.63.4
Release:        %autorelease
Summary:        An SVG library based on cairo
License:        LGPL-2.1-or-later AND Apache-2.0 AND BSD-3-Clause AND MIT AND MPL-2.0 AND Unicode-3.0 AND Unicode-DFS-2016
URL:            https://gnome.pages.gitlab.gnome.org/librsvg/devel-docs/
VCS:            git:https://gitlab.gnome.org/GNOME/librsvg.git
#!RemoteAsset:  sha256:31f07d9350dad3f8964fd613c31309ac160fdef13dfac59df6fd082de78d6e8f
Source0:        https://download.gnome.org/sources/librsvg/2.63/librsvg-%{version}.tar.xz
# Pango 1.58.1 changed text decoration extents; https://gitlab.gnome.org/GNOME/librsvg/-/commit/55a08a24cbd93c042872d6b95f7bb59d3460a0f3
#!RemoteAsset:  sha256:880edfa63d7e2de0ba46a772f28f59cafcf6ac90e2fc5d4aee084c14909834df
Source1:        https://raw.githubusercontent.com/GNOME/librsvg/a54d44a043ce83e6404c9d044560133971a1beda/rsvg/tests/fixtures/reftests/svg1.1/text-text-03-b-ref.png
BuildSystem:    meson

BuildOption(conf):  -Davif=enabled
%if %{with doc}
BuildOption(conf):  -Ddocs=enabled
%else
BuildOption(conf):  -Ddocs=disabled
%endif
BuildOption(conf):  -Dintrospection=enabled
BuildOption(conf):  -Dpixbuf=enabled
BuildOption(conf):  -Dpixbuf-loader=enabled
BuildOption(conf):  -Drsvg-convert=enabled
%if %{with tests}
BuildOption(conf):  -Dtests=true
%else
BuildOption(conf):  -Dtests=false
%endif
BuildOption(conf):  -Dvala=enabled

BuildRequires:  crate(assert-cmd-2/default) >= 2.1.1
BuildRequires:  crate(bitflags-2/default) >= 2.0.0
BuildRequires:  crate(cairo-rs-0.22/default) >= 0.22.0
BuildRequires:  crate(cairo-rs-0.22/pdf) >= 0.22.0
BuildRequires:  crate(cairo-rs-0.22/png) >= 0.22.0
BuildRequires:  crate(cairo-rs-0.22/ps) >= 0.22.0
BuildRequires:  crate(cairo-rs-0.22/svg) >= 0.22.0
BuildRequires:  crate(cairo-rs-0.22/v1-16) >= 0.22.0
BuildRequires:  crate(cairo-rs-0.22/v1-18) >= 0.22.0
BuildRequires:  crate(cairo-sys-rs-0.22/default) >= 0.22.0
BuildRequires:  crate(cast-0.3/default) >= 0.3.0
BuildRequires:  crate(chrono-0.4/clock) >= 0.4.23
BuildRequires:  crate(chrono-0.4/std) >= 0.4.23
BuildRequires:  crate(clap-4/cargo) >= 4.0.17
BuildRequires:  crate(clap-4/default) >= 4.0.17
BuildRequires:  crate(clap-4/derive) >= 4.0.17
BuildRequires:  crate(clap-complete-4/default) >= 4.0.5
BuildRequires:  crate(criterion-0.8/default) >= 0.8.2
BuildRequires:  crate(cssparser-0.37/default) >= 0.37.0
BuildRequires:  crate(cssparser-color-0.5/default) >= 0.5.0
BuildRequires:  crate(data-url-0.3/default) >= 0.3.0
BuildRequires:  crate(encoding-rs-0.8/default) >= 0.8.32
BuildRequires:  crate(float-cmp-0.10/default) >= 0.10.0
BuildRequires:  crate(gdk-pixbuf-0.22/default) >= 0.22.0
BuildRequires:  crate(gdk-pixbuf-sys-0.22/default) >= 0.22.0
BuildRequires:  crate(gio-0.22/default) >= 0.22.0
BuildRequires:  crate(gio-sys-0.22/default) >= 0.22.0
BuildRequires:  crate(gio-unix-0.22/default) >= 0.22.0
BuildRequires:  crate(gio-win32-0.22/default) >= 0.22.0
BuildRequires:  crate(glib-0.22/default) >= 0.22.0
BuildRequires:  crate(glib-sys-0.22/default) >= 0.22.0
BuildRequires:  crate(gobject-sys-0.22/default) >= 0.22.0
BuildRequires:  crate(image-0.25/avif-native) >= 0.25.0
BuildRequires:  crate(image-0.25/gif) >= 0.25.0
BuildRequires:  crate(image-0.25/jpeg) >= 0.25.0
BuildRequires:  crate(image-0.25/png) >= 0.25.0
BuildRequires:  crate(image-0.25/webp) >= 0.25.0
BuildRequires:  crate(itertools-0.15/default) >= 0.15.0
BuildRequires:  crate(language-tags-0.3/default) >= 0.3.1
BuildRequires:  crate(libc-0.2/default) >= 0.2.0
BuildRequires:  crate(libfuzzer-sys-0.4/default) >= 0.4.0
BuildRequires:  crate(locale-config-0.3/default) >= 0.3.0
BuildRequires:  crate(lopdf-0.44/default) >= 0.44.0
BuildRequires:  crate(markup5ever-0.39/default) >= 0.39.0
BuildRequires:  crate(matches-0.1/default) >= 0.1.0
BuildRequires:  crate(mutants-0.0.4/default) >= 0.0.4
BuildRequires:  crate(nalgebra-0.35/default) >= 0.35.0
BuildRequires:  crate(num-traits-0.2/default) >= 0.2.0
BuildRequires:  crate(pango-0.22/default) >= 0.22.0
BuildRequires:  crate(pango-0.22/v1-46) >= 0.22.0
BuildRequires:  crate(pangocairo-0.22/default) >= 0.22.0
BuildRequires:  crate(png-0.18/default) >= 0.18.0
BuildRequires:  crate(precomputed-hash-0.1/default) >= 0.1.1
BuildRequires:  crate(predicates-3/default) >= 3.0.3
BuildRequires:  crate(pretty-assertions-1/default) >= 1.4.1
BuildRequires:  crate(proptest-1/default) >= 1.0.0
BuildRequires:  crate(quick-error-2/default) >= 2.0.0
BuildRequires:  crate(rayon-1/default) >= 1.0.0
BuildRequires:  crate(rctree-0.6/default) >= 0.6.0
BuildRequires:  crate(regex-1/default) >= 1.7.1
BuildRequires:  crate(rgb-0.8/argb) >= 0.8.0
BuildRequires:  crate(rgb-0.8/default) >= 0.8.0
BuildRequires:  crate(selectors-0.40/default) >= 0.40.0
BuildRequires:  crate(serde-1/default) >= 1.0.0
BuildRequires:  crate(serde-1/derive) >= 1.0.0
BuildRequires:  crate(serde-json-1/default) >= 1.0.0
BuildRequires:  crate(shell-words-1/default) >= 1.1.0
BuildRequires:  crate(string-cache-0.10/default) >= 0.10.0
BuildRequires:  crate(system-deps-9/default) >= 9.0.0
BuildRequires:  crate(tempfile-3/default) >= 3.0.0
BuildRequires:  crate(tinyvec-1/alloc) >= 1.2.0
BuildRequires:  crate(tinyvec-1/default) >= 1.2.0
BuildRequires:  crate(tinyvec-1/rustc-1-55) >= 1.2.0
BuildRequires:  crate(url-2/default) >= 2.0.0
BuildRequires:  crate(xml5ever-0.39/default) >= 0.39.0
BuildRequires:  crate(yeslogic-fontconfig-sys-6/default) >= 6.0.0
BuildRequires:  meson >= 1.3.0
BuildRequires:  rust >= 1.92.0
BuildRequires:  rust-rpm-macros
BuildRequires:  cargo-c >= 0.10.10
BuildRequires:  pkgconfig(dav1d) >= 1.3.0
BuildRequires:  pkgconfig(gobject-introspection-1.0) >= 1.39.0
BuildRequires:  pkgconfig(cairo) >= %{cairo_version}
BuildRequires:  pkgconfig(cairo-gobject) >= %{cairo_version}
BuildRequires:  pkgconfig(cairo-pdf) >= %{cairo_version}
BuildRequires:  pkgconfig(cairo-png) >= %{cairo_version}
BuildRequires:  pkgconfig(cairo-ps) >= %{cairo_version}
BuildRequires:  pkgconfig(cairo-svg) >= %{cairo_version}
BuildRequires:  pkgconfig(freetype2) >= 20.0.14
BuildRequires:  pkgconfig(harfbuzz) >= 2.0.0
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(gdk-pixbuf-2.0) >= 2.20
BuildRequires:  pkgconfig(gio-2.0) >= 2.50
BuildRequires:  pkgconfig(gio-unix-2.0)
BuildRequires:  pkgconfig(glib-2.0) >= 2.50
BuildRequires:  pkgconfig(gmodule-2.0) >= 2.50
BuildRequires:  pkgconfig(libxml-2.0) >= 2.9.0
BuildRequires:  pkgconfig(pango) >= 1.50
BuildRequires:  pkgconfig(pangocairo) >= 1.50
BuildRequires:  pkgconfig(pangoft2) >= 1.50
BuildRequires:  pkgconfig(vapigen) >= 0.17.1.26
%if %{with doc}
BuildRequires:  pkgconfig(gi-docgen) >= 2021.1
BuildRequires:  python3dist(docutils)
%endif

Requires:       cairo%{?_isa} >= %{cairo_version}
Requires:       cairo-gobject%{?_isa} >= %{cairo_version}

%description
Librsvg renders SVG documents on Cairo surfaces. It includes rsvg-convert and
a GdkPixbuf loader for applications that display SVG images.

%package        devel
Summary:        Libraries and include files for developing with librsvg
%if %{with doc}
License:        LGPL-2.1-or-later AND (Apache-2.0 OR GPL-3.0-or-later) AND CC0-1.0 AND MIT AND OFL-1.1
%else
License:        LGPL-2.1-or-later
%endif
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Development files for librsvg.

%prep -a
%rust_setup_registry
rm -f Cargo.lock

%build -p
cargo generate-lockfile --offline

%install -a
# Only normal dependencies of the installed Rust targets contribute notices.
cargo tree --locked --offline --prefix none -e normal,no-proc-macro \
    -p librsvg-c -p rsvg_convert -p pixbufloader-svg \
    --features librsvg-c/avif,librsvg-c/capi,librsvg-c/pixbuf,rsvg_convert/avif > runtime-tree
awk 'NF >= 2 && $3 !~ /^\(\// { sub(/^v/, "", $2); print $1 "-" $2 }' runtime-tree | sort -u > runtime-crates
dest=$PWD/crate-licenses
mkdir -p "$dest"
(
    cd "%{_datadir}/cargo/registry"
    while read -r crate; do
        find "$crate" -type f \( -ipath "$crate/license*" -o -ipath "$crate/licence*" \
            -o -ipath "$crate/copying*" -o -ipath "$crate/notice*" -o -ipath "$crate/copyright*" \
            -o -ipath "$crate/unlicense*" -o -path "$crate/src/unicode_tables/LICENSE-UNICODE" \) \
            -exec cp --parents -t "$dest" -- {} +
    done
) < runtime-crates

%if %{with doc}
mkdir -p doc-licenses
for license in Apache-2.0 CC0-1.0 GPL-3.0-or-later MIT OFL-1.1; do
    cp "%{_defaultlicensedir}/gi-docgen/LICENSES/$license.txt" doc-licenses/
done
%endif

%check -p
%if %{with tests}
if ! pkg-config --atleast-version=1.58.1 pango; then
    install -m 0644 %{SOURCE1} rsvg/tests/fixtures/reftests/svg1.1/text-text-03-b-ref.png
fi
%endif

%files
%doc NEWS README.md
%license COPYING.LIB crate-licenses
%{_libdir}/librsvg-2.so.*
%{_libdir}/gdk-pixbuf-2.0/2.10.0/loaders/libpixbufloader_svg.so
%{_datadir}/thumbnailers/librsvg.thumbnailer
%{_libdir}/girepository-1.0/Rsvg-2.0.typelib
%{_bindir}/rsvg-convert
%if %{with doc}
%{_mandir}/man1/rsvg-convert.1*
%endif

%files devel
%if %{with doc}
%{_docdir}/Rsvg-2.0
%license doc-licenses
%endif
%{_libdir}/librsvg-2.so
%{_includedir}/librsvg-2.0/
%{_libdir}/pkgconfig/librsvg-2.0.pc
%{_datadir}/gir-1.0/Rsvg-2.0.gir
%{_datadir}/vala/vapi/librsvg-2.0.vapi
%{_datadir}/vala/vapi/librsvg-2.0.deps

%changelog
%autochangelog
