# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-shell
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Abstract bash executor seam (ctx.shell) for the DeepSeek Harness
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:a330bca40b729dada5bfaaadac93e3d9cc7413a80167d77238dc353cfb6fc83f
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-shell/-/dsh-shell-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-shell) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sandbox) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sandbox) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Abstract bash executor seam (ctx.shell) for the DeepSeek Harness

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-shell/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-shell/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-shell

%changelog
%autochangelog
