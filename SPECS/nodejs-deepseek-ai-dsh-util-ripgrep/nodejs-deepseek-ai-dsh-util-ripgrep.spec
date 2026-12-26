# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-util-ripgrep
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Packaged ripgrep resolution and subprocess streaming helpers
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:01bfa37ef21174366ed055e05b68a4142e16a76d074da9be81abe169d2520dae
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-util-ripgrep/-/dsh-util-ripgrep-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-util-ripgrep) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@vscode/ripgrep) = 1.18.0
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
Requires:       npm(@vscode/ripgrep) = 1.18.0
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5

%description
Packaged ripgrep resolution and subprocess streaming helpers

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-ripgrep/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-ripgrep/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-ripgrep

%changelog
%autochangelog
