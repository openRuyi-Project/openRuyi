# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-storage-json
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        JSON file KV storage backend for the DeepSeek Harness storage hub
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:3108dbd4c0811446469f848a6a441e0e78b013e1c1b4ae8d9bcc188be9055761
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-storage-json/-/dsh-storage-json-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-storage-json) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/dsh-storage) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/dsh-storage) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
JSON file KV storage backend for the DeepSeek Harness storage hub

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-storage-json/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-storage-json/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-storage-json

%changelog
%autochangelog
