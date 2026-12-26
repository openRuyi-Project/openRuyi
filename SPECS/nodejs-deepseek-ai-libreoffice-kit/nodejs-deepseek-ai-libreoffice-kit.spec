# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-libreoffice-kit
Version:        0.2.5
Release:        %autorelease
Summary:        Convert, recalculate, and render Office documents with prebuilt LibreOffice
License:        MPL-2.0
URL:            https://github.com/deepseek-ai/dsh-libreoffice-kit
VCS:            git:https://github.com/deepseek-ai/dsh-libreoffice-kit.git
#!RemoteAsset:  sha256:1dc56a9b06fbfc821007aabef85221d2220f9b7bf1a3fe6c79b5871f7205b1ce
Source0:        https://registry.npmjs.org/@deepseek-ai/libreoffice-kit/-/libreoffice-kit-0.2.5.tgz
Provides:       npm(@deepseek-ai/libreoffice-kit) = 0.2.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(fflate) = 0.8.2
BuildRequires:  npm(fontkit) = 2.0.4
BuildRequires:  npm(saxes) = 6.0.0
BuildRequires:  npm(koffi) = 3.1.1
Requires:       npm(fflate) = 0.8.2
Requires:       npm(fontkit) = 2.0.4
Requires:       npm(saxes) = 6.0.0
Requires:       npm(koffi) = 3.1.1

%description
Convert, recalculate, and render Office documents with prebuilt LibreOffice

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/libreoffice-kit/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/libreoffice-kit/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/libreoffice-kit

%changelog
%autochangelog
