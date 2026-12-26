# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-scope
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Scoped-context registration primitive (scope tags, scope-filtered event dispatch) for the DeepSeek Harness
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:5277f639da882c5298700cafcd50510fc1f9c5d795c13b14fc20c1e296a6d751
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-scope/-/dsh-scope-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-scope) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Scoped-context registration primitive (scope tags, scope-filtered event dispatch) for the DeepSeek Harness

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-scope/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-scope/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-scope

%changelog
%autochangelog
