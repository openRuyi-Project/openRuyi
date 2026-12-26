# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-formdata-polyfill
Version:        4.0.10
Release:        %autorelease
Summary:        HTML5 `FormData` for Browsers and Node.
License:        MIT
URL:            https://jimmywarting@github.com/jimmywarting/FormData
VCS:            git:https://jimmywarting@github.com/jimmywarting/FormData.git
#!RemoteAsset:  sha256:81a259f4a6ed8b061ad179da28743da60b1825f888bc99268b0d0f5aa94e8a17
Source0:        https://registry.npmjs.org/formdata-polyfill/-/formdata-polyfill-4.0.10.tgz
Provides:       npm(formdata-polyfill) = 4.0.10
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(fetch-blob) = 3.2.0
Requires:       npm(fetch-blob) = 3.2.0

%description
HTML5 `FormData` for Browsers and Node.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/formdata-polyfill/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/formdata-polyfill/package.json

%files
%{_prefix}/lib/node_modules/formdata-polyfill

%changelog
%autochangelog
