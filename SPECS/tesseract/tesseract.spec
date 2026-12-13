# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           tesseract
Version:        5.5.5
Release:        %autorelease
Summary:        Raw OCR Engine
License:        Apache-2.0
URL:            https://github.com/tesseract-ocr/tesseract
VCS:            git:https://github.com/tesseract-ocr/tesseract.git
#!RemoteAsset:  sha256:b02cf6f37cfc95be5bf7e4b2d39e51997b1ac41f7beb4e2bd16777bb67561c79
Source0:        https://github.com/tesseract-ocr/tesseract/archive/%{version}/%{name}-%{version}.tar.gz
BuildSystem:    cmake

BuildOption(conf):  -DTESSDATA_PREFIX=%{_datadir}/%{name}
BuildOption(conf):  -DENABLE_CCACHE=OFF
BuildOption(conf):  -DBUILD_TRAINING_TOOLS=ON
BuildOption(conf):  -DUSE_SYSTEM_ICU=ON

# Install configs below TESSDATA_PREFIX, build training helper libs statically
# https://src.fedoraproject.org/rpms/tesseract/blob/rawhide/f/tesseract_cmake.patch
Patch2000:      2000-tesseract-cmake.patch

BuildRequires:  cmake
BuildRequires:  asciidoc
BuildRequires:  docbook-xsl
BuildRequires:  libxslt
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(icu-i18n)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(lept) >= 1.74
BuildRequires:  pkgconfig(libarchive)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libtiff-4)
BuildRequires:  pkgconfig(pango) >= 1.38.0
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  pkgconfig(pangoft2)

Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description
A commercial quality OCR engine originally developed at HP between 1985 and
1995. In 1995, this engine was among the top 3 evaluated by UNLV. It was
open-sourced by HP and UNLV in 2005.

Trained language data (traineddata files) is not part of this package and
has to be installed into %{_datadir}/%{name}/tessdata separately.

%package        libs
Summary:        Shared libraries for %{name}
Requires:       %{name}-common = %{version}-%{release}

%description    libs
The %{name}-libs package contains shared libraries for %{name}.

%package        common
Summary:        Configuration files for %{name}
BuildArch:      noarch

%description    common
The %{name}-common package contains configuration files for %{name}.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Requires:       pkgconfig(lept)

%description    devel
The %{name}-devel package contains header files for developing
applications that use %{name}.

%package        tools
Summary:        Training tools for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    tools
The %{name}-tools package contains tools for training %{name}.

%build -a
# Manually build man pages, cmake does not build them
man_xslt=http://docbook.sourceforge.net/release/xsl/current/manpages/docbook.xsl
for file in doc/*.asc; do
    asciidoc -b docbook -d manpage -o - $file | \
        XML_CATALOG_FILES=%{_sysconfdir}/xml/catalog xsltproc --nonet -o ${file/.asc/} $man_xslt -
done

%install -a
install -d %{buildroot}%{_mandir}/man1 %{buildroot}%{_mandir}/man5
install -p -m0644 doc/*.1 %{buildroot}%{_mandir}/man1/
install -p -m0644 doc/*.5 %{buildroot}%{_mandir}/man5/
# Static helper libraries are only used to link the training tools
rm -f %{buildroot}%{_libdir}/libcommon_training.a
rm -f %{buildroot}%{_libdir}/libunicharset_training.a
rm -f %{buildroot}%{_libdir}/libpango_training.a

%files
%doc AUTHORS ChangeLog README.md
%license LICENSE
%{_bindir}/%{name}
%{_mandir}/man1/tesseract.1*

%files libs
%license LICENSE
%{_libdir}/lib%{name}.so.5.5
%{_libdir}/lib%{name}.so.%{version}

%files common
%license LICENSE
%dir %{_datadir}/%{name}
%dir %{_datadir}/%{name}/tessdata
%{_datadir}/%{name}/tessdata/configs/
%{_datadir}/%{name}/tessdata/tessconfigs/

%files devel
%{_includedir}/%{name}/
%{_libdir}/lib%{name}.so
%{_libdir}/cmake/%{name}/
%{_libdir}/pkgconfig/%{name}.pc

%files tools
%{_bindir}/ambiguous_words
%{_bindir}/classifier_tester
%{_bindir}/cntraining
%{_bindir}/combine_lang_model
%{_bindir}/combine_tessdata
%{_bindir}/dawg2wordlist
%{_bindir}/lstmeval
%{_bindir}/lstmtraining
%{_bindir}/merge_unicharsets
%{_bindir}/mftraining
%{_bindir}/set_unicharset_properties
%{_bindir}/shapeclustering
%{_bindir}/text2image
%{_bindir}/unicharset_extractor
%{_bindir}/wordlist2dawg
%{_mandir}/man1/ambiguous_words.1*
%{_mandir}/man1/classifier_tester.1*
%{_mandir}/man1/cntraining.1*
%{_mandir}/man1/combine_lang_model.1*
%{_mandir}/man1/combine_tessdata.1*
%{_mandir}/man1/dawg2wordlist.1*
%{_mandir}/man1/lstmeval.1*
%{_mandir}/man1/lstmtraining.1*
%{_mandir}/man1/merge_unicharsets.1*
%{_mandir}/man1/mftraining.1*
%{_mandir}/man1/set_unicharset_properties.1*
%{_mandir}/man1/shapeclustering.1*
%{_mandir}/man1/text2image.1*
%{_mandir}/man1/unicharset_extractor.1*
%{_mandir}/man1/wordlist2dawg.1*
%{_mandir}/man5/unicharambigs.5*
%{_mandir}/man5/unicharset.5*

%changelog
%autochangelog
