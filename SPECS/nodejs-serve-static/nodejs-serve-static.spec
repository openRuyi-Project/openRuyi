# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-serve-static
Version:        2.2.1
Release:        %autorelease
Summary:        Serve static files
License:        MIT
URL:            expressjs/serve-static
VCS:            git:expressjs/serve-static.git
#!RemoteAsset:  sha256:4a4862a8880a97e76c5449d46ee20b3a1c49e50cd4fbef309bacbfafdeb304bc
Source0:        https://registry.npmjs.org/serve-static/-/serve-static-2.2.1.tgz
Provides:       npm(serve-static) = 2.2.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(encodeurl) = 2.0.3
BuildRequires:  npm(escape-html) = 1.0.3
BuildRequires:  npm(parseurl) = 1.3.3
BuildRequires:  npm(send) = 1.2.1
Requires:       npm(encodeurl) = 2.0.3
Requires:       npm(escape-html) = 1.0.3
Requires:       npm(parseurl) = 1.3.3
Requires:       npm(send) = 1.2.1

%description
Serve static files

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/serve-static/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/serve-static/package.json

%files
%{_prefix}/lib/node_modules/serve-static

%changelog
%autochangelog
